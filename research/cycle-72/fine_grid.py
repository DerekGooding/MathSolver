import eigenvalue_flow
results = eigenvalue_flow.construct_GLM_operator(1.0, 1000)
for r in results:
    if 0.3 < r['x'] < 0.8:
        print(f"{r['x']:.4f} | {r['det']:>12.4e} | {r['min_eig']:>12.4f} | {r['neg_count']}")
