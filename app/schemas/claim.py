from pydantic import BaseModel


class ClaimCreate(BaseModel):
    claimant_name: str
    claimant_email: str
    proof: str


class ClaimResponse(BaseModel):
    id: int
    lost_item_id: int
    claimant_name: str
    claimant_email: str
    proof: str
    status: str

    class Config:
        from_attributes = True