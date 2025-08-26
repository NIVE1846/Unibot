from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Dict, Optional


@dataclass
class Message:
    role: str  # 'student' or 'bot'
    content: str


@dataclass
class UniBot:
    conversation: List[Message] = field(default_factory=list)

    def add_message(self, role: str, content: str) -> None:
        self.conversation.append(Message(role=role, content=content.strip()))

    def last_student_message(self) -> Optional[str]:
        for message in reversed(self.conversation):
            if message.role == "student":
                return message.content
        return None

    def respond(self, question: str) -> str:
        question_norm = question.strip().lower()
        self.add_message("student", question)

        # If unclear question
        if not question_norm or question_norm in {"?", "help", "hi", "hello", "hey"}:
            reply = (
                "Hello! How can I help you with academics, admissions, courses, syllabus, fees, placements, "
                "scholarships, hostel, events, or general campus information?"
            )
            self.add_message("bot", reply)
            return reply

        # Route to intent
        reply = self._route_and_answer(question_norm)
        self.add_message("bot", reply)
        return reply

    def _route_and_answer(self, q: str) -> str:
        # Admissions
        if any(k in q for k in ["admission", "apply", "eligibility", "cut off", "cutoff", "entrance"]):
            if "b.sc" in q or "bsc" in q or "b sc" in q:
                return (
                    "Admission requires 12th pass with Physics, Chemistry, and Mathematics. For detailed eligibility and "
                    "cut-offs, please check the official university admission portal."
                )
            return (
                "Admissions depend on program and intake. Please refer to the university admission portal or prospectus "
                "for eligibility, important dates, and application steps."
            )

        # Courses / Syllabus / Academics
        if any(k in q for k in ["course", "courses", "syllabus", "curriculum", "semester", "credit", "exam"]):
            if "syllabus" in q and ("cse" in q or "computer" in q or "cs" in q):
                return (
                    "The Computer Science syllabus includes core programming, data structures, algorithms, DBMS, OS, and "
                    "electives. Please see the department page or syllabus PDF on the university website for the latest."
                )
            return (
                "You can find course lists, semester plans, and syllabus PDFs on the department's page of the university "
                "website or in the academic handbook."
            )

        # Fees
        if any(k in q for k in ["fee", "fees", "tuition", "payment"]):
            if "hostel" in q:
                return (
                    "Hostel fees vary from ₹40,000 – ₹60,000 per year depending on room type. Please refer to the hostel "
                    "section of the university website for exact details."
                )
            return (
                "Tuition and other fees vary by program. Please check the Fees section on the university website or the "
                "prospectus for the detailed breakdown."
            )

        # Placements
        if any(k in q for k in ["placement", "placements", "placement drive", "career", "recruitment"]):
            if any(k in q for k in ["when", "start", "schedule", "date", "timeline"]):
                return (
                    "The placement season usually starts in October for final-year students. Please contact the Placement "
                    "Cell or visit the Career Services section on the university website for the latest schedule."
                )
            return (
                "The Placement Cell shares company lists, schedules, and eligibility each season. Visit the Career Services "
                "page or contact the Placement Cell for current information."
            )

        # Scholarships
        if any(k in q for k in ["scholarship", "scholarships", "financial aid", "fee waiver"]):
            return (
                "The university offers merit-based and need-based scholarships. Please review the Scholarships page on the "
                "official website and contact the Scholarship/Fee Office for eligibility and application timelines."
            )

        # Hostel
        if any(k in q for k in ["hostel", "accommodation", "mess", "dorm", "residence"]):
            return (
                "Hostel facilities include furnished rooms, mess, and basic amenities. Allocation is usually based on "
                "availability and priority. For room types, rules, and fees, see the Hostel section on the university website."
            )

        # Events
        if any(k in q for k in ["event", "fest", "orientation", "workshop", "seminar", "hackathon"]):
            return (
                "Campus events are announced on the Events/News page and department notice boards. For dates and "
                "registrations, please check the official website or follow the university social channels."
            )

        # General campus info
        if any(k in q for k in ["campus", "library", "timing", "transport", "canteen", "clubs", "sports"]):
            return (
                "General campus information including library hours, transport, canteen, clubs, and sports is available on "
                "the Campus Life section of the official website or at the respective offices."
            )

        # Fallback unknown
        return "I’m not sure about that. Please contact the university office for detailed information."