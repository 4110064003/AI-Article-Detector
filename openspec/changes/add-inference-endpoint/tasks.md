## 1. Implementation
- [ ] 1.1 Create HTTP endpoint `/v1/inference` (POST)
- [ ] 1.2 Implement input validation (content-type, schema)
- [ ] 1.3 Wire model loader and inference handler
- [ ] 1.4 Add logging, metrics hooks (Prometheus) and error handling

## 2. Tests
- [ ] 2.1 Unit tests for input validation and inference handler
- [ ] 2.2 Integration test: containerized service receives image and returns expected schema

## 3. Documentation
- [ ] 3.1 Add spec delta in `openspec/changes/add-inference-endpoint/specs/ai_inference/spec.md`
- [ ] 3.2 Update README with example curl request and expected response

## 4. Deployment
- [ ] 4.1 Ensure Dockerfile supports model artifact mounting
- [ ] 4.2 Add CI job for validation and integration test
