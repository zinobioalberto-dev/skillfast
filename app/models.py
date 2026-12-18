from datetime import datetime
from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import relationship
from app.core.database import Base


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    slug = Column(String(120), unique=True, nullable=False, index=True)
    title = Column(String(160), nullable=False)
    area = Column(String(100), nullable=False)
    duration_label = Column(String(60), nullable=False)
    workload_hours = Column(Integer, nullable=False)
    practical_ratio = Column(String(40), default="70% prático / 30% teórico")
    price_mzn = Column(Float, nullable=False)
    summary = Column(Text, nullable=False)
    syllabus = Column(Text, nullable=False)
    preview_video_url = Column(String(300), default="")

    modules = relationship("Module", back_populates="course", cascade="all, delete-orphan")
    enrollments = relationship("Enrollment", back_populates="course", cascade="all, delete-orphan")
    announcements = relationship("Announcement", back_populates="course", cascade="all, delete-orphan")


class Module(Base):
    __tablename__ = "modules"

    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    title = Column(String(160), nullable=False)
    order_index = Column(Integer, default=1)
    quiz_question = Column(Text, nullable=False)
    quiz_options = Column(Text, nullable=False)  # separadas por "||"
    quiz_correct_index = Column(Integer, default=0)
    quiz_pass_score = Column(Integer, default=70)

    course = relationship("Course", back_populates="modules")
    lessons = relationship("Lesson", back_populates="module", cascade="all, delete-orphan")
    certificates = relationship("Certificate", back_populates="module", cascade="all, delete-orphan")


class Lesson(Base):
    __tablename__ = "lessons"

    id = Column(Integer, primary_key=True, index=True)
    module_id = Column(Integer, ForeignKey("modules.id"), nullable=False)
    title = Column(String(160), nullable=False)
    video_provider = Column(String(50), default="external")
    external_video_url = Column(String(300), nullable=False)
    practical_task = Column(Text, nullable=False)
    order_index = Column(Integer, default=1)

    module = relationship("Module", back_populates="lessons")
    completions = relationship("LessonCompletion", back_populates="lesson", cascade="all, delete-orphan")


class Enrollment(Base):
    __tablename__ = "enrollments"
    __table_args__ = (UniqueConstraint("student_email", "course_id", name="uq_student_course"),)

    id = Column(Integer, primary_key=True, index=True)
    student_name = Column(String(140), nullable=False)
    student_email = Column(String(160), nullable=False, index=True)
    payment_method = Column(String(40), nullable=False)  # mpesa | emola | card | manual
    payment_reference = Column(String(120), default="")
    status = Column(String(30), default="pending")  # pending | active
    created_at = Column(DateTime, default=datetime.utcnow)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)

    course = relationship("Course", back_populates="enrollments")


class LessonCompletion(Base):
    __tablename__ = "lesson_completions"
    __table_args__ = (UniqueConstraint("student_email", "lesson_id", name="uq_student_lesson"),)

    id = Column(Integer, primary_key=True, index=True)
    student_email = Column(String(160), nullable=False, index=True)
    lesson_id = Column(Integer, ForeignKey("lessons.id"), nullable=False)
    completed_at = Column(DateTime, default=datetime.utcnow)

    lesson = relationship("Lesson", back_populates="completions")


class Certificate(Base):
    __tablename__ = "certificates"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(40), unique=True, nullable=False, index=True)
    student_name = Column(String(140), nullable=False)
    student_email = Column(String(160), nullable=False, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    module_id = Column(Integer, ForeignKey("modules.id"), nullable=False)
    score = Column(Integer, nullable=False)
    pdf_path = Column(String(260), nullable=False)
    issued_at = Column(DateTime, default=datetime.utcnow)

    module = relationship("Module", back_populates="certificates")


class Announcement(Base):
    __tablename__ = "announcements"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(160), nullable=False)
    message = Column(Text, nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=True)  # None = todos os alunos
    created_at = Column(DateTime, default=datetime.utcnow)

    course = relationship("Course", back_populates="announcements")


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(140), nullable=False)
    email = Column(String(160), unique=True, nullable=False, index=True)
    role = Column(String(20), default="student")  # admin | student | facilitator
    password_hash = Column(String(255), nullable=False)


class FacilitatorEvaluation(Base):
    __tablename__ = "facilitator_evaluations"

    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False, unique=True)
    gate_criteria = Column(Text, nullable=False)  # Markdown/text
    rubric = Column(Text, nullable=False)  # Markdown table or JSON
    proficiency_scale = Column(Text, nullable=False)  # Markdown/text
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    course = relationship("Course")
    submissions = relationship("FacilitatorEvaluationSubmission", back_populates="evaluation", cascade="all, delete-orphan")


class FacilitatorEvaluationSubmission(Base):
    __tablename__ = "facilitator_evaluation_submissions"

    id = Column(Integer, primary_key=True, index=True)
    evaluation_id = Column(Integer, ForeignKey("facilitator_evaluations.id"), nullable=False)
    student_name = Column(String(140), nullable=False)
    student_email = Column(String(160), nullable=False, index=True)
    facilitator_name = Column(String(140), nullable=False)
    facilitator_email = Column(String(160), nullable=False)
    gate_passed = Column(Boolean, default=False)
    rubric_scores = Column(Text, nullable=False)  # JSON: {"dimension": score}
    total_score = Column(Integer, nullable=False)
    proficiency_level = Column(String(50), nullable=False)  # Autónomo | Apto supervisionado | Em treino
    process_adjustments = Column(Text, default="")  # Ajuste de Processo
    notes = Column(Text, default="")
    created_at = Column(DateTime, default=datetime.utcnow)

    evaluation = relationship("FacilitatorEvaluation", back_populates="submissions")
