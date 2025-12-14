try:
    print("Starting transformer test...")
    from detector.model_transformer import predict_proba

    samples = [
        "I had a wonderful time visiting my grandparents last summer. The smell of the sea and the sound of the waves made it unforgettable.",
        "This research proposes a novel architecture that integrates attention-based pooling with convolutional modules, achieving state-of-the-art performance on multiple benchmarks."
    ]

    res = predict_proba(samples)
    print("Result:", res)
except Exception as e:
    print("Error during test:", repr(e))
