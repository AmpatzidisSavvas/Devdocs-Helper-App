from typing import Literal
from pydantic import BaseModel, Field

ProviderType = Literal["gemini", "ollama"]

class SourceRef(BaseModel):
    file: str | None = Field(default=None, description="Όνομα αρχείου τεκμηρίωσης")
    section: str | None = Field(default=None, description="Τίτλος ενότητας/heading ή null αν δεν υπάρχει")

class RAGResponse(BaseModel):
    answer: str = Field(description="Σαφής τεχνική απάντηση στα ελληνικά")
    code_snippet: str | None = Field(
        default=None,
        description="Σχετικό απόσπασμα κώδικα από/βάση της τεκμηρίωσης ή null",
    )
    sources: list[SourceRef] = Field(
        default_factory=list,
        description="Λίστα πηγών τεκμηρίωσης που χρησιμοποιήθηκαν",
    )
    found_in_docs: bool = Field(
        description="True αν η απάντηση τεκμηριώνεται στα αρχεία, False αλλιώς"
    )
    provider_used: str | None = Field(
        default=None, description="Πάροχος που απάντησε (gemini ή ollama)"
    )
    model_used: str | None = Field(
        default=None, description="Όνομα μοντέλου που χρησιμοποιήθηκε"
    )

class QueryRequest(BaseModel):
    question: str = Field(..., min_length=2, description="Ερώτηση χρήστη")
    provider: ProviderType | None = Field(
        default=None, description="Επιλογή παρόχου: 'gemini' ή 'ollama'"
    )
    model: str | None = Field(
        default=None, description="Προαιρετική παράκαμψη ονόματος μοντέλου"
    )

class ProvidersInfoResponse(BaseModel):
    default_provider: str
    gemini_model: str
    ollama_model: str
    ollama_base_url: str