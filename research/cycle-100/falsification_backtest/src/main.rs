use std::time::Instant;

#[derive(Clone, Copy, Default, Debug)]
struct KahanSum {
    sum: f64,
    c: f64,
}

impl KahanSum {
    fn new() -> Self {
        Self { sum: 0.0, c: 0.0 }
    }
    fn add(&mut self, val: f64) {
        let y = val - self.c;
        let t = self.sum + y;
        self.c = (t - self.sum) - y;
        self.sum = t;
    }
    fn total(&self) -> f64 {
        self.sum
    }
}

const EULER_GAMMA: f64 = 0.577215664901532860606512090082402431042;

#[derive(Clone, Debug)]
struct SieveSnapshot {
    target: u64,
    p: u64,
    theta: f64,
    psi: f64,
    mertens: f64,
    sum_p2: f64,
    sum_p26: f64,
    true_log_R_inf: f64,
    true_log_R_26: f64,
    ca_log_n_eps: f64,
    ca_true_log_G: f64,
}

fn main() {
    let targets = vec![1_000_000u64, 10_000_000u64, 100_000_000u64, 1_000_000_000u64, 10_000_000_000u64];
    let max_target = *targets.last().unwrap();
    println!("Initializing segmented sieve up to {}...", max_target);
    let start_time = Instant::now();

    let sqrt_limit = (max_target as f64).sqrt() as usize + 1;
    let mut is_prime_small = vec![true; sqrt_limit + 1];
    is_prime_small[0] = false;
    is_prime_small[1] = false;
    for i in 2..=((sqrt_limit as f64).sqrt() as usize) {
        if is_prime_small[i] {
            let mut j = i * i;
            while j <= sqrt_limit {
                is_prime_small[j] = false;
                j += i;
            }
        }
    }
    let base_primes: Vec<u64> = (2..=sqrt_limit).filter(|&i| is_prime_small[i]).map(|i| i as u64).collect();
    println!("Base primes up to {}: count = {}", sqrt_limit, base_primes.len());

    // Precompute prime powers p^k (k >= 2) up to max_target
    let mut prime_powers: Vec<(u64, f64)> = Vec::new();
    for &p in &base_primes {
        let log_p = (p as f64).ln();
        let mut pk = p as u128 * p as u128;
        while pk <= max_target as u128 {
            prime_powers.push((pk as u64, log_p));
            pk *= p as u128;
        }
    }
    prime_powers.sort_by_key(|&(pk, _)| pk);
    println!("Precomputed prime powers k >= 2: count = {}", prime_powers.len());

    // Small primes up to 200,000 for CA small-prime k_p >= 2 calculation
    let ca_cutoff = 200_000u64;
    let small_primes_for_ca: Vec<u64> = base_primes.iter().copied().filter(|&p| p <= ca_cutoff).collect();

    let mut snapshots: Vec<SieveSnapshot> = Vec::new();
    let mut current_target_idx = 0;

    let segment_size = 524_288u64; // 512K segment
    let mut segment = vec![true; segment_size as usize];

    let mut low = 2u64;
    let mut theta = KahanSum::new();
    let mut mertens = KahanSum::new();
    let mut sum_p2 = KahanSum::new();
    let mut sum_p26 = KahanSum::new();
    let mut last_prime = 0u64;

    while low <= max_target && current_target_idx < targets.len() {
        let high = (low + segment_size - 1).min(max_target + 1000);
        let curr_len = (high - low + 1) as usize;
        segment[..curr_len].fill(true);

        for &p in &base_primes {
            if p * p > high {
                break;
            }
            let mut start = ((low + p - 1) / p) * p;
            if start < p * p {
                start = p * p;
            }
            let mut idx = (start - low) as usize;
            let step = p as usize;
            while idx < curr_len {
                segment[idx] = false;
                idx += step;
            }
        }

        for i in 0..curr_len {
            if segment[i] {
                let p = low + i as u64;

                // Check if this prime exceeds current target
                while current_target_idx < targets.len() && p > targets[current_target_idx] {
                    let tgt = targets[current_target_idx];
                    let theta_val = theta.total();
                    let mertens_val = mertens.total();
                    let p2_val = sum_p2.total();
                    let p26_val = sum_p26.total();

                    // Compute psi(last_prime)
                    let mut psi_val = theta_val;
                    for &(pk, log_q) in &prime_powers {
                        if pk <= last_prime {
                            psi_val += log_q;
                        } else {
                            break;
                        }
                    }

                    // True log(R_inf(p#) e^-gamma)
                    let log_log_theta = theta_val.ln().ln();
                    let true_log_r_inf = mertens_val - EULER_GAMMA - log_log_theta;

                    // True log(R_26(p#) e^-gamma)
                    // sum_{q <= p} log(1 - q^-26) - log(1 - 1/q) = mertens_val + sum_p26
                    let true_log_r_26 = mertens_val + p26_val - EULER_GAMMA - log_log_theta;

                    // CA numbers:
                    let x1 = last_prime as f64;
                    let eps = -(1.0 - 1.0 / x1).ln() / x1.ln();

                    let mut extra_log_n = 0.0f64;
                    let mut extra_log_sig = 0.0f64;
                    for &q in &small_primes_for_ca {
                        let qf = q as f64;
                        if qf * qf > 2.0 * x1 * 2.0 {
                            break;
                        }
                        let val = -(1.0 - qf.powf(-eps)).ln() / qf.ln();
                        let kp = val.floor() as i64;
                        if kp > 1 {
                            extra_log_n += (kp - 1) as f64 * qf.ln();
                            extra_log_sig += (1.0 - qf.powf(-(kp + 1) as f64)).ln() - (1.0 - qf.powi(-2)).ln();
                        }
                    }

                    let ca_log_n = theta_val + extra_log_n;
                    let ca_log_sig = mertens_val + p2_val + extra_log_sig;
                    let ca_log_g = ca_log_sig - EULER_GAMMA - ca_log_n.ln().ln();

                    snapshots.push(SieveSnapshot {
                        target: tgt,
                        p: last_prime,
                        theta: theta_val,
                        psi: psi_val,
                        mertens: mertens_val,
                        sum_p2: p2_val,
                        sum_p26: p26_val,
                        true_log_R_inf: true_log_r_inf,
                        true_log_R_26: true_log_r_26,
                        ca_log_n_eps: ca_log_n,
                        ca_true_log_G: ca_log_g,
                    });

                    println!("Captured snapshot at target = 10^{}: largest prime p = {}", (tgt as f64).log10().round() as u32, last_prime);
                    current_target_idx += 1;
                }

                last_prime = p;
                let pf = p as f64;
                theta.add(pf.ln());
                mertens.add(-(1.0 - 1.0 / pf).ln());
                sum_p2.add((1.0 - 1.0 / (pf * pf)).ln());
                sum_p26.add((1.0 - pf.powi(-26)).ln());
            }
        }

        low += segment_size;
    }

    println!("\n=== SIEVE COMPLETED IN {:.2?} ===", start_time.elapsed());
    println!("\nOUTPUT JSON DATA FOR DOWNSTREAM PYTHON COMPARISON:");
    println!("[");
    for (i, s) in snapshots.iter().enumerate() {
        let comma = if i + 1 < snapshots.len() { "," } else { "" };
        println!(
            "  {{\"target\": {}, \"p\": {}, \"theta\": {:.10}, \"psi\": {:.10}, \"true_log_R_inf\": {:.12e}, \"true_log_R_26\": {:.12e}, \"ca_true_log_G\": {:.12e}}}{}",
            s.target, s.p, s.theta, s.psi, s.true_log_R_inf, s.true_log_R_26, s.ca_true_log_G, comma
        );
    }
    println!("]");
}
