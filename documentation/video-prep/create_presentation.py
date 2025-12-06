#!/usr/bin/env python
"""Generate PowerPoint presentation for the video."""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE


def add_speaker_notes(slide, notes_text):
    """Add speaker notes to a slide."""
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = notes_text


def add_title_slide(prs, title, subtitle, notes=""):
    """Add a title slide."""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)
    p.alignment = PP_ALIGN.CENTER

    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(1))
    tf = subtitle_box.text_frame
    p = tf.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(24)
    p.font.color.rgb = RGBColor(80, 80, 80)
    p.alignment = PP_ALIGN.CENTER

    if notes:
        add_speaker_notes(slide, notes)
    return slide


def add_section_slide(prs, title, speaker="", notes=""):
    """Add a section divider slide."""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(10), Inches(7.5))
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(0, 51, 102)
    shape.line.fill.background()

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(3), Inches(9), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER

    if speaker:
        speaker_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.5), Inches(9), Inches(0.5))
        tf = speaker_box.text_frame
        p = tf.paragraphs[0]
        p.text = f"Speaker: {speaker}"
        p.font.size = Pt(20)
        p.font.color.rgb = RGBColor(200, 200, 200)
        p.alignment = PP_ALIGN.CENTER

    if notes:
        add_speaker_notes(slide, notes)
    return slide


def add_content_slide(prs, title, bullets, notes=""):
    """Add a content slide with bullet points."""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)

    bullet_box = slide.shapes.add_textbox(Inches(0.7), Inches(1.5), Inches(8.5), Inches(5.5))
    tf = bullet_box.text_frame
    tf.word_wrap = True

    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"• {bullet}"
        p.font.size = Pt(24)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.space_after = Pt(14)

    if notes:
        add_speaker_notes(slide, notes)
    return slide


def add_two_column_slide(prs, title, left_title, left_bullets, right_title, right_bullets, notes=""):
    """Add a two-column content slide."""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)

    # Left column
    left_title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(4.3), Inches(0.5))
    tf = left_title_box.text_frame
    p = tf.paragraphs[0]
    p.text = left_title
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 102, 153)

    left_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(4.3), Inches(5))
    tf = left_box.text_frame
    tf.word_wrap = True
    for i, bullet in enumerate(left_bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"• {bullet}"
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.space_after = Pt(8)

    # Right column
    right_title_box = slide.shapes.add_textbox(Inches(5.2), Inches(1.2), Inches(4.3), Inches(0.5))
    tf = right_title_box.text_frame
    p = tf.paragraphs[0]
    p.text = right_title
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 102, 153)

    right_box = slide.shapes.add_textbox(Inches(5.2), Inches(1.8), Inches(4.3), Inches(5))
    tf = right_box.text_frame
    tf.word_wrap = True
    for i, bullet in enumerate(right_bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"• {bullet}"
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.space_after = Pt(8)

    if notes:
        add_speaker_notes(slide, notes)
    return slide


def add_architecture_slide(prs, notes=""):
    """Add the system architecture slide."""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "How Our Three Components Work Together"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)

    # Input box
    input_shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4), Inches(1.2), Inches(2), Inches(0.6))
    input_shape.fill.solid()
    input_shape.fill.fore_color.rgb = RGBColor(173, 216, 230)
    input_shape.text_frame.paragraphs[0].text = "Patient Symptoms"
    input_shape.text_frame.paragraphs[0].font.size = Pt(14)
    input_shape.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Embedding box
    embed_shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4), Inches(2.1), Inches(2), Inches(0.6))
    embed_shape.fill.solid()
    embed_shape.fill.fore_color.rgb = RGBColor(144, 238, 144)
    embed_shape.text_frame.paragraphs[0].text = "MiniLM Embeddings"
    embed_shape.text_frame.paragraphs[0].font.size = Pt(14)
    embed_shape.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Vector DB box (left)
    vec_shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(3.2), Inches(2.2), Inches(0.8))
    vec_shape.fill.solid()
    vec_shape.fill.fore_color.rgb = RGBColor(255, 200, 150)
    tf = vec_shape.text_frame
    tf.paragraphs[0].text = "FAISS Vector Index"
    tf.paragraphs[0].font.size = Pt(12)
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    p = tf.add_paragraph()
    p.text = "Similar Case Retrieval"
    p.font.size = Pt(10)
    p.alignment = PP_ALIGN.CENTER

    # Classifier box (right)
    class_shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.3), Inches(3.2), Inches(2.2), Inches(0.8))
    class_shape.fill.solid()
    class_shape.fill.fore_color.rgb = RGBColor(255, 200, 150)
    tf = class_shape.text_frame
    tf.paragraphs[0].text = "PyTorch Classifier"
    tf.paragraphs[0].font.size = Pt(12)
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    p = tf.add_paragraph()
    p.text = "384→256→128→96 classes"
    p.font.size = Pt(10)
    p.alignment = PP_ALIGN.CENTER

    # Similar cases box
    sim_shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(4.3), Inches(2.2), Inches(0.6))
    sim_shape.fill.solid()
    sim_shape.fill.fore_color.rgb = RGBColor(144, 238, 144)
    sim_shape.text_frame.paragraphs[0].text = "Top 5 Similar Cases"
    sim_shape.text_frame.paragraphs[0].font.size = Pt(12)
    sim_shape.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Predictions box
    pred_shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.3), Inches(4.3), Inches(2.2), Inches(0.6))
    pred_shape.fill.solid()
    pred_shape.fill.fore_color.rgb = RGBColor(144, 238, 144)
    pred_shape.text_frame.paragraphs[0].text = "Top 3 Diagnoses + %"
    pred_shape.text_frame.paragraphs[0].font.size = Pt(12)
    pred_shape.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # LLM box
    llm_shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4), Inches(5.2), Inches(2), Inches(0.6))
    llm_shape.fill.solid()
    llm_shape.fill.fore_color.rgb = RGBColor(255, 200, 150)
    llm_shape.text_frame.paragraphs[0].text = "GPT via Azure"
    llm_shape.text_frame.paragraphs[0].font.size = Pt(14)
    llm_shape.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Output box
    output_shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(3.5), Inches(6.1), Inches(3), Inches(0.7))
    output_shape.fill.solid()
    output_shape.fill.fore_color.rgb = RGBColor(221, 160, 221)
    tf = output_shape.text_frame
    tf.paragraphs[0].text = "Final Recommendation"
    tf.paragraphs[0].font.size = Pt(12)
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    p = tf.add_paragraph()
    p.text = "Diagnosis + Prescriptions + Explanation"
    p.font.size = Pt(10)
    p.alignment = PP_ALIGN.CENTER

    if notes:
        add_speaker_notes(slide, notes)
    return slide


def add_results_slide(prs, notes=""):
    """Add a slide with specific results."""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Example: Real System Output"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)

    # Input section
    input_label = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(0.4))
    tf = input_label.text_frame
    p = tf.paragraphs[0]
    p.text = "Input:"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 102, 153)

    input_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(1.6), Inches(9), Inches(0.6))
    input_box.fill.solid()
    input_box.fill.fore_color.rgb = RGBColor(240, 240, 240)
    input_box.text_frame.paragraphs[0].text = '"fever, persistent cough, and fatigue"'
    input_box.text_frame.paragraphs[0].font.size = Pt(18)
    input_box.text_frame.paragraphs[0].font.italic = True
    input_box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Output section
    output_label = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(0.4))
    tf = output_label.text_frame
    p = tf.paragraphs[0]
    p.text = "System Output:"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 102, 153)

    results = [
        ("Primary Diagnosis:", "Influenza (78% confidence)"),
        ("Alternatives:", "Bronchitis (12%), Common Cold (6%)"),
        ("Prescriptions:", "Oseltamivir, Acetaminophen, Dextromethorphan"),
        ("Explanation:", "Combination of fever, cough, and fatigue characteristic of viral respiratory infection..."),
    ]

    y_pos = 3.0
    for label, value in results:
        label_box = slide.shapes.add_textbox(Inches(0.7), Inches(y_pos), Inches(2.5), Inches(0.4))
        tf = label_box.text_frame
        p = tf.paragraphs[0]
        p.text = label
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = RGBColor(80, 80, 80)

        value_box = slide.shapes.add_textbox(Inches(3.2), Inches(y_pos), Inches(6), Inches(0.4))
        tf = value_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = value
        p.font.size = Pt(16)
        p.font.color.rgb = RGBColor(50, 50, 50)

        y_pos += 0.6

    if notes:
        add_speaker_notes(slide, notes)
    return slide


def add_metrics_slide(prs, notes=""):
    """Add a slide with key metrics."""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Project Metrics"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)

    metrics = [
        ("320", "Clinical Cases", "from merged Kaggle datasets"),
        ("96", "Disease Categories", "influenza to stroke"),
        ("92%", "Data Match Rate", "symptom-to-drug linking"),
        ("~700KB", "Total Model Size", "lightweight & deployable"),
    ]

    start_x = 0.3
    for i, (value, label, detail) in enumerate(metrics):
        x = start_x + (i * 2.4)

        val_box = slide.shapes.add_textbox(Inches(x), Inches(1.8), Inches(2.2), Inches(1))
        tf = val_box.text_frame
        p = tf.paragraphs[0]
        p.text = value
        p.font.size = Pt(44)
        p.font.bold = True
        p.font.color.rgb = RGBColor(0, 102, 153)
        p.alignment = PP_ALIGN.CENTER

        label_box = slide.shapes.add_textbox(Inches(x), Inches(2.8), Inches(2.2), Inches(0.5))
        tf = label_box.text_frame
        p = tf.paragraphs[0]
        p.text = label
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = RGBColor(80, 80, 80)
        p.alignment = PP_ALIGN.CENTER

        detail_box = slide.shapes.add_textbox(Inches(x), Inches(3.3), Inches(2.2), Inches(0.5))
        tf = detail_box.text_frame
        p = tf.paragraphs[0]
        p.text = detail
        p.font.size = Pt(12)
        p.font.color.rgb = RGBColor(120, 120, 120)
        p.alignment = PP_ALIGN.CENTER

    # Graceful degradation section
    deg_title = slide.shapes.add_textbox(Inches(0.5), Inches(4.3), Inches(9), Inches(0.5))
    tf = deg_title.text_frame
    p = tf.paragraphs[0]
    p.text = "Graceful Degradation: System Stays Available"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)

    modes = [
        ("Full Hybrid", "Classifier + RAG + LLM", RGBColor(0, 150, 0)),
        ("Fallback 1", "RAG + LLM only", RGBColor(200, 150, 0)),
        ("Fallback 2", "Classifier + LLM only", RGBColor(200, 150, 0)),
        ("Minimum", "LLM only", RGBColor(200, 100, 0)),
    ]

    x_pos = 0.5
    for mode, desc, color in modes:
        mode_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x_pos), Inches(5), Inches(2.2), Inches(1))
        mode_box.fill.solid()
        mode_box.fill.fore_color.rgb = color
        tf = mode_box.text_frame
        tf.paragraphs[0].text = mode
        tf.paragraphs[0].font.size = Pt(14)
        tf.paragraphs[0].font.bold = True
        tf.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        p = tf.add_paragraph()
        p.text = desc
        p.font.size = Pt(10)
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.alignment = PP_ALIGN.CENTER
        x_pos += 2.4

    if notes:
        add_speaker_notes(slide, notes)
    return slide


def add_closing_slide(prs, notes=""):
    """Add closing slide."""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Thank You"
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)
    p.alignment = PP_ALIGN.CENTER

    names_box = slide.shapes.add_textbox(Inches(0.5), Inches(3.8), Inches(9), Inches(1))
    tf = names_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Nitin Nagavel & Jason Smith"
    p.font.size = Pt(28)
    p.font.color.rgb = RGBColor(80, 80, 80)
    p.alignment = PP_ALIGN.CENTER

    q_box = slide.shapes.add_textbox(Inches(0.5), Inches(5), Inches(9), Inches(0.6))
    tf = q_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Questions?"
    p.font.size = Pt(24)
    p.font.italic = True
    p.font.color.rgb = RGBColor(100, 100, 100)
    p.alignment = PP_ALIGN.CENTER

    if notes:
        add_speaker_notes(slide, notes)
    return slide


def main():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # Slide 1: Title
    add_title_slide(
        prs,
        "Hybrid AI Prescription\nRecommendation System",
        "Nitin Nagavel & Jason Smith\nAI in Healthcare Course",
        notes="""NITIN SPEAKS:
Hello, I'm Nitin Nagavel, and together with my partner Jason Smith, we're presenting our Hybrid AI Prescription Recommendation System."""
    )

    # Slide 2: The Problem
    add_content_slide(
        prs,
        "The Challenge in Healthcare",
        [
            "Physicians face cognitive overload with thousands of diseases",
            "Medication catalog keeps expanding",
            "Healthcare demand growing faster than provider supply",
            "Need: Faster, informed decision-making tools"
        ],
        notes="""NITIN SPEAKS:
Healthcare professionals today face an overwhelming challenge. With thousands of possible diseases and an ever-expanding catalog of medications, physicians experience significant cognitive overload when trying to match patient symptoms with appropriate treatments. This problem gets worse as the demand for healthcare grows faster than the number of available providers."""
    )

    # Slide 3: Our Solution
    add_content_slide(
        prs,
        "Our Solution: Three AI Approaches Combined",
        [
            "Neural network classifier for disease prediction",
            "Vector database for retrieving similar historical cases",
            "Large language model for natural language synthesis",
            "Result: Confidence scores + prescriptions + clinical reasoning"
        ],
        notes="""NITIN SPEAKS:
To address this, we built an intelligent clinical decision support system that combines three AI approaches into one platform: a neural network for disease prediction, a vector database for retrieving similar historical cases, and a large language model for generating natural language recommendations.

What makes our system unique is that it doesn't just provide a diagnosis. It offers confidence scores, relevant prescriptions, and detailed clinical reasoning. This gives healthcare providers the context they need to make informed decisions quickly.

Now I'll hand it over to Jason to explain how we built it."""
    )

    # Slide 4: Method Section
    add_section_slide(prs, "Method", "Jason",
        notes="""JASON SPEAKS:
Thanks Nitin. Let me walk you through how our system works."""
    )

    # Slide 5: Data Sources
    add_two_column_slide(
        prs,
        "Training Data: Two Kaggle Datasets",
        "Symptom Dataset (348 records)",
        [
            "Fever, cough, fatigue, difficulty breathing",
            "Age, gender, blood pressure",
            "Cholesterol levels",
            "Confirmed diagnosis labels"
        ],
        "Drug Dataset (14,000+ associations)",
        [
            "Disease-to-medication mappings",
            "Comprehensive drug coverage",
            "Merged → 320 clinical cases",
            "96 diagnoses (flu to stroke)"
        ],
        notes="""JASON SPEAKS:
We trained our system on two publicly available datasets from Kaggle. The first contains 348 patient records with symptoms like fever, cough, fatigue, and difficulty breathing, along with demographic information. The second provides over fourteen thousand disease-to-drug associations. We merged these datasets to create 320 complete clinical cases spanning 96 different diagnoses, from common conditions like influenza and asthma to more serious ones like tuberculosis and stroke."""
    )

    # Slide 6: Architecture
    add_architecture_slide(
        prs,
        notes="""JASON SPEAKS:
Our system has three main components that work together.

First, we use a sentence transformer model called MiniLM to convert symptom descriptions into numerical vectors. This captures semantic meaning, so phrases like "high fever with persistent cough" and "elevated temperature with dry coughing" are recognized as similar even though the words are different.

Second, these vectors are stored in an index using FAISS, a popular open-source library for similarity search. When a patient describes their symptoms, we retrieve the five most similar historical cases from our training data in milliseconds. This is our retrieval augmented generation component.

Third, we have a neural network classifier that predicts the top three most likely diagnoses with confidence percentages. It uses two hidden layers with dropout to prevent overfitting on our limited data.

Finally, both the similar cases and the classifier predictions are sent to a GPT model through Azure OpenAI. The language model synthesizes everything into a coherent recommendation with a diagnosis, prescriptions, and a clinical explanation.

Now back to Nitin for our results."""
    )

    # Slide 7: Results Section
    add_section_slide(prs, "Results", "Nitin",
        notes="""NITIN SPEAKS:
Thanks Jason. Let me share what we achieved."""
    )

    # Slide 8: Example Output
    add_results_slide(
        prs,
        notes="""NITIN SPEAKS:
Our system successfully processes natural language symptom descriptions and returns structured recommendations. For example, when we input "fever, persistent cough, and fatigue," the system predicted Influenza with 78 percent confidence. It also suggested alternative diagnoses like Bronchitis at 12 percent and Common Cold at 6 percent. It recommended appropriate medications including Oseltamivir and Acetaminophen, and provided a detailed explanation of the clinical reasoning behind these suggestions."""
    )

    # Slide 9: Metrics
    add_metrics_slide(
        prs,
        notes="""NITIN SPEAKS:
In terms of metrics, we achieved a 92 percent match rate when merging our two datasets. The vector index retrieves similar cases in sub-millisecond time. Our trained classifier can distinguish between 96 disease categories. And the complete model package is only about 700 kilobytes, making it lightweight and easy to deploy.

One important design feature is graceful degradation. Our system operates in multiple modes. If the classifier fails, it falls back to using just the vector database plus the language model. If the vector database is unavailable, it uses the classifier plus language model. At minimum, it can operate in language-model-only mode. This ensures the system remains available even when individual components fail.

We also built a complete web application with a FastAPI backend and React frontend, allowing users to interact with the system through an intuitive interface.

Now Jason will discuss future directions."""
    )

    # Slide 10: Future Section
    add_section_slide(prs, "Future Directions", "Jason",
        notes="""JASON SPEAKS:
Thanks Nitin. Let me talk about what we'd improve and where this project could go."""
    )

    # Slide 11: What We'd Improve
    add_two_column_slide(
        prs,
        "Lessons Learned & Future Work",
        "What We'd Do Differently",
        [
            "Use larger dataset (MIMIC-IV)",
            "Add symptom severity & duration",
            "More rigorous train/val/test splits",
            "Formal accuracy benchmarking"
        ],
        "Future Directions",
        [
            "Add lab results, imaging data",
            "Clinical validation with hospitals",
            "Integrate medical literature citations",
            "Evaluate fairness across demographics"
        ],
        notes="""JASON SPEAKS:
If we had more time, we would use a larger dataset like MIMIC-IV for better diagnostic coverage. We'd also include more detailed symptom information like severity, duration, and progression, rather than just yes-or-no indicators. And we'd implement more rigorous evaluation with proper train-validation-test splits.

Looking forward, there are several exciting directions this project could take.

First, we could expand input types to incorporate medical history, lab results, vital signs, and even imaging data for more nuanced recommendations.

Second, partnering with healthcare institutions to run clinical validation studies would help establish real-world utility and safety.

Third, integrating peer-reviewed medical literature into our retrieval system would provide evidence-based citations for recommendations.

Finally, evaluating performance across demographic groups would help ensure equitable recommendations, since training data often reflects historical healthcare disparities."""
    )

    # Slide 12: Conclusion
    add_content_slide(
        prs,
        "Key Takeaways",
        [
            "Hybrid AI combines strengths of multiple approaches",
            "Neural networks provide precision with confidence scores",
            "RAG grounds recommendations in real historical cases",
            "LLMs enable natural language interaction",
            "AI should augment—not replace—physician expertise"
        ],
        notes="""JASON SPEAKS:
In conclusion, our hybrid AI system demonstrates that combining traditional machine learning with modern generative AI creates more capable and trustworthy medical assistants. While this is an educational prototype, the architecture points toward a future where AI augments physician expertise without replacing it.

Thank you for watching."""
    )

    # Slide 13: Thank You
    add_closing_slide(
        prs,
        notes="""[END OF PRESENTATION]

Both speakers can answer questions if this is a live presentation."""
    )

    # Save
    output_path = "presentation.pptx"
    prs.save(output_path)
    print(f"Presentation saved to: {output_path}")
    print(f"Total slides: {len(prs.slides)}")


if __name__ == "__main__":
    main()
