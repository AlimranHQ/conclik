class CapabilityAssessmentEngine:

    def __init__(self):
        self.assessments = []


    def assess(self, capability, metrics):

        assessment = {
            "capability": capability,
            "metrics": metrics,
            "assessed": True
        }

        self.assessments.append(assessment)

        return {
            "status": "capability_assessment_completed",
            "assessment": assessment,
            "count": len(self.assessments)
        }


    def list_assessments(self):

        return {
            "status": "capability_assessments_available",
            "assessments": self.assessments,
            "count": len(self.assessments)
        }
