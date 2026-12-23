# AI Face Camera
## AI Transformation Model Candidate Research

### 1. Research Objective

Identify pretrained AI models suitable for the commercial development of AI Face Camera.

The selected technology must support facial identity transformation, preserve expressions and movements, and offer a realistic deployment path on Windows computers.

### 2. Candidate 1: InSwapper-128

**Developer:** InsightFace

**Technology:** ONNX face-swapping model.

**Advantages:**
- Established face-swapping architecture.
- Existing Python integration examples.
- ONNX model format.
- Potential for local inference.

**Limitations:**
- Public pretrained weights are restricted to non-commercial research.
- Commercial licensing must be obtained separately.
- Local real-time commercial offerings currently emphasise NVIDIA GPU hardware.

**Decision:** Conditional candidate. Investigate commercial licensing and hardware requirements.

### 3. Candidate 2: GHOST

**Developer:** ai-forever

**Technology:** Deep-learning face-swapping model.

**Advantages:**
- FaceFusion lists the GHOST model under Apache 2.0.
- FaceFusion provides an ONNX-based integration.
- Worth investigating for local inference.

**Limitations:**
- All associated face detection and recognition dependencies require separate licence verification.
- Intel CPU and GPU performance has not been established.
- Real-time performance on the development laptop is unknown.

**Decision:** Primary research candidate.

### 4. Candidate 3: LivePortrait

**Developer:** Kuaishou Visual Generation and Interaction Center

**Technology:** Portrait animation and movement transfer.

**Advantages:**
- MIT-licensed project.
- Supports portrait animation.
- Provides facial movement and expression control.

**Limitations:**
- Not a direct replacement for our intended face-swapping architecture.
- Original implementation includes InsightFace models with non-commercial restrictions.

**Decision:** Secondary research candidate for future portrait animation features.

### 5. Candidate 4: CrossFace

**Developer:** FaceFusion

**Technology:** Facial embedding conversion.

**Advantages:**
- Listed under OpenRAIL-M.
- Supports compatibility between different facial embedding systems.

**Limitations:**
- Not an independent face-swapping model.
- Requires integration with other facial recognition and transformation models.

**Decision:** Supporting technology only.

### 6. Initial Model Selection

GHOST is selected for further investigation because its listed model licence is Apache 2.0.

This is not final commercial approval.

The complete pipeline must still be reviewed, including:

- Model weights.
- Face detection.
- Facial recognition.
- Embedding conversion.
- Face alignment.
- Model distribution.
- Third-party dependencies.

### 7. Hardware Evaluation

Development hardware:

- Intel Core i5-8365U.
- 16 GB RAM.
- Intel UHD Graphics 620.
- Windows 11 Pro 64-bit.

Required testing:

- CPU inference.
- Intel GPU inference where supported.
- RAM consumption.
- Processing FPS.
- Output quality.
- Video stability.

### 8. Current Decision

No transformation model has been approved or installed.

GHOST will undergo further licensing and technical investigation before a prototype is developed.

---

**Project:** AI Face Camera  
**Research Stage:** Model Candidate Evaluation  
**Commercial Goal:** Windows desktop AI face transformation software.
### 9. GHOST Technical Investigation

**Model formats:** ONNX

**Available model variants:**
- ghost_1_256: approximately 515 MB.
- ghost_2_256: approximately 739 MB.

**Additional component:**
- CrossFace embedding converter.

**Licensing concerns:**
- GHOST is listed under Apache 2.0.
- CrossFace is listed under OpenRAIL-M.
- FaceFusion lists ArcFace as Non-Commercial.
- The complete pipeline is not yet approved for commercial use.

**Hardware concerns:**
- Intel CPU compatibility requires testing.
- Intel UHD 620 GPU compatibility requires testing.
- Real-time performance is unknown.

**Current decision:**
Continue technical and licensing investigation.
Do not download or integrate the models yet.
### 10. Original GHOST Repository Investigation

**Official repository:** https://github.com/ai-forever/ghost

**Code licence:** Apache 2.0.

**Technical observations:**
- The original implementation uses ArcFace for facial identity processing.
- Its training implementation contains CUDA-specific operations.
- FaceFusion's ONNX integration uses a CrossFace embedding converter.
- The original implementation and FaceFusion integration have different dependency arrangements.

**Outstanding questions:**
- Can all required pretrained weights be used commercially?
- Can the complete inference pipeline operate without NVIDIA CUDA?
- Can the model run efficiently using OpenVINO?
- Can the required components be redistributed with our application?

**Decision:** GHOST remains an experimental candidate. No commercial approval has been granted.
### 11. Intel Hardware Compatibility Investigation

**Development hardware:**
- Intel Core i5-8365U.
- Intel UHD Graphics 620.
- 16 GB RAM.
- Windows 11 Pro 64-bit.

**Original GHOST implementation:**
- Uses PyTorch.
- Contains CUDA-dependent operations.
- Requires adaptation for CPU-only execution.

**ONNX implementation:**
- FaceFusion provides ONNX-based GHOST models.
- ONNX Runtime CPU inference is a potential option.
- OpenVINO compatibility requires testing.
- Intel GPU acceleration is not yet confirmed.

**Current strategy:**
Investigate ONNX-based inference before considering the original PyTorch implementation.

**Performance status:** Unknown. No transformation benchmark has been performed.
### 12. GHOST Implementation Comparison

#### Original GHOST
- Uses PyTorch.
- Original inference code explicitly calls CUDA.
- Not immediately suitable for our Intel-only hardware.
- Requires adaptation and additional testing.

#### FaceFusion ONNX Implementation
- Provides a separate ONNX-based GHOST implementation.
- Current model registry includes ghost_3_256.
- Uses crossface_ghost as an embedding converter.
- Potential candidate for OpenVINO inference.

#### Preferred Technical Direction

Investigate the FaceFusion ONNX implementation.

Test:
- ONNX model compatibility.
- OpenVINO CPU inference.
- Intel GPU inference.
- Complete pipeline dependencies.
- Commercial licensing of every component.

**Decision:** Preferred research direction, not yet approved for integration.
### 12. GHOST Implementation Comparison

#### Original GHOST
- Uses PyTorch.
- Original inference implementation contains CUDA-dependent operations.
- Requires adaptation and additional testing for Intel hardware.

#### FaceFusion ONNX Implementation

Available models:
- ghost_1_256: approximately 515 MB.
- ghost_2_256: approximately 739 MB.
- ghost_3_256: approximately 856 MB.

Supporting model:
- crossface_ghost.onnx: approximately 22.1 MB.

Licensing:
- GHOST: Apache 2.0.
- CrossFace: OpenRAIL-M.
- ArcFace: Non-Commercial according to FaceFusion's licence registry.

Technical direction:
- Investigate ONNX inference.
- Evaluate OpenVINO CPU execution.
- Evaluate Intel GPU execution.
- Audit all model and dependency licences.

#### Preferred Technical Direction

Investigate the FaceFusion ONNX implementation.

**Decision:** Research candidate only. No commercial approval or integration yet.
### 12. GHOST Implementation Comparison

#### Original GHOST
- Uses PyTorch.
- Original inference implementation contains CUDA-dependent operations.
- Requires adaptation and additional testing for Intel hardware.

#### FaceFusion ONNX Implementation

Available models:
- ghost_1_256: approximately 515 MB.
- ghost_2_256: approximately 739 MB.
- ghost_3_256: approximately 856 MB.

Supporting model:
- crossface_ghost.onnx: approximately 22.1 MB.

Licensing:
- GHOST: Apache 2.0.
- CrossFace: OpenRAIL-M.
- ArcFace: Non-Commercial according to FaceFusion's licence registry.

Technical direction:
- Investigate ONNX inference.
- Evaluate OpenVINO CPU execution.
- Evaluate Intel GPU execution.
- Audit all model and dependency licences.

#### Preferred Technical Direction

Investigate the FaceFusion ONNX implementation.

**Decision:** Research candidate only. No commercial approval or integration yet.