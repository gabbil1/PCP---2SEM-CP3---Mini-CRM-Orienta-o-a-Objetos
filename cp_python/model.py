from datetime import date

class Lead:
    def __init__(self, name, company, email, stage):
        self.name = name
        self.company = company
        self.email = email
        self.company = company
        self.stage = stage
        self.created = date.today().isoformat()

    def model_leads(self):
        #Modelar/estruturar um lead como um dicionários simples
        return{
            "name": self.name,
            "company": self.company,
            "email": self.email,
            "stage": self.stage,
            "created": self.created
        }