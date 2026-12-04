
import os
from time import perf_counter

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.concurrency import run_in_threadpool

from app.services.image_service import validate_image, optimize_image
from app.services.gemini_service import analyze_handwriting
from app.services.math_service import verify_steps
from app.services.hint_service import generate_hint
from app.schemas.verification import VerificationRequest


app = FastAPI(
    title="MathMitra",
    description="Your personal AI Maths Tutor that helps students debug their mathematical thinking.",
    version="1.0.0"
)


# CORS configuration for local development and production.
frontend_url = os.getenv("FRONTEND_URL")

allowed_origins = ["http://localhost:5173"]

if frontend_url:
    allowed_origins.append(frontend_url)

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to MathMitra",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "MathMitra Backend"
    }


@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    image_bytes = await file.read()

    if not validate_image(image_bytes):
        raise HTTPException(
            status_code=400,
            detail="Invalid image. Please upload a valid image."
        )

    return {
        "message": "Image uploaded successfully",
        "filename": file.filename,
        "size": len(image_bytes),
        "status": "validated"
    }


@app.post("/analyze")
async def analyze_image(file: UploadFile = File(...)):

    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail="Please upload an image file."
        )

    image_bytes = await file.read()

    if not validate_image(image_bytes):
        raise HTTPException(
            status_code=400,
            detail="Invalid image. Please upload a valid image."
        )

    try:
        optimized_bytes, optimized_mime = optimize_image(image_bytes)

        result = await run_in_threadpool(
            analyze_handwriting,
            optimized_bytes,
            optimized_mime
        )

        return {
            "message": "Handwriting analysis completed",
            "analysis": result,
            "status": "success"
        }

    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Gemini analysis failed: {str(exc)}"
        )


@app.post("/verify")
def verify_mathematics(request: VerificationRequest):
    return verify_steps(request.steps)


@app.post("/tutor")
async def tutor_image(
    file: UploadFile = File(...),
    learner_type: str = Form("quick")
):

    total_start = perf_counter()
    timings = {}

    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail="Please upload an image file."
        )

    try:
        # Stage 1: Read, validate and optimize image.
        stage_start = perf_counter()

        image_bytes = await file.read()

        if not validate_image(image_bytes):
            raise HTTPException(
                status_code=400,
                detail="Invalid image. Please upload a valid image."
            )

        original_size = len(image_bytes)

        optimized_bytes, optimized_mime = optimize_image(image_bytes)

        optimized_size = len(optimized_bytes)

        timings["image_processing_ms"] = round(
            (perf_counter() - stage_start) * 1000, 2
        )

        print(
            f"Image size: {original_size / 1024:.2f} KB "
            f"-> {optimized_size / 1024:.2f} KB"
        )

        # Stage 2: Extract handwriting using Gemini.
        stage_start = perf_counter()

        extracted = await run_in_threadpool(
            analyze_handwriting,
            optimized_bytes,
            optimized_mime
        )

        timings["gemini_analysis_ms"] = round(
            (perf_counter() - stage_start) * 1000, 2
        )

        # Stage 3: Verify mathematical steps.
        stage_start = perf_counter()

        verification = verify_steps(extracted["steps"])

        timings["math_verification_ms"] = round(
            (perf_counter() - stage_start) * 1000, 2
        )

        # Stage 4: Generate personalized guidance.
        stage_start = perf_counter()

        tutoring = generate_hint(
            verification,
            extracted["steps"],
            learner_type
        )

        timings["hint_generation_ms"] = round(
            (perf_counter() - stage_start) * 1000, 2
        )

        # Calculate total processing time.
        timings["total_processing_ms"] = round(
            (perf_counter() - total_start) * 1000, 2
        )

        print("\n========== MATHMITRA PERFORMANCE ==========")

        for stage, duration in timings.items():
            print(f"{stage}: {duration} ms")

        print("===========================================\n")

        return {
            "message": "Student solution processed",
            "question": extracted.get("question"),
            "steps": extracted["steps"],
            "unclear_content": extracted.get("unclear_content", []),
            "verification": verification,
            "tutoring": tutoring,
            "processing_time_ms": timings["total_processing_ms"],
            "stage_timings_ms": timings,
            "image_size_kb": {
                "original": round(original_size / 1024, 2),
                "optimized": round(optimized_size / 1024, 2)
            },
            "status": "success"
        }

    except HTTPException:
        raise

    except Exception as exc:
        print(f"\nMathMitra processing failed: {str(exc)}")

        raise HTTPException(
            status_code=502,
            detail=f"Tutor processing failed: {str(exc)}"
        )
