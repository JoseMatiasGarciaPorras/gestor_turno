from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, date

# --- USER & AUTH SCHEMAS ---
class UserBase(BaseModel):
    email: str
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str
    registration_key: str
    role: Optional[str] = "encargado"
    supervisor_key: Optional[str] = None

class UserLogin(BaseModel):
    email: str
    password: str

class UserResponse(UserBase):
    id: int
    role: str
    created_at: datetime

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None


# --- OPERATOR SCHEMAS ---
class OperatorBase(BaseModel):
    name: str
    operator_number: str
    is_active: bool = True

class OperatorCreate(OperatorBase):
    pass

class OperatorResponse(OperatorBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# --- PART REFERENCE SCHEMAS ---
class PartReferenceBase(BaseModel):
    code: str
    side_type: Optional[str] = "Única"  # IZQ, DCH, Única, Variante A, Variante B

class PartReferenceCreate(PartReferenceBase):
    pass

class PartReferenceResponse(PartReferenceBase):
    id: int

    class Config:
        from_attributes = True

# --- PART SCHEMAS ---
class PartBase(BaseModel):
    name: str
    description: Optional[str] = None
    is_montaje: bool = False

class PartCreate(PartBase):
    references: List[PartReferenceCreate] = []

class PartResponse(PartBase):
    id: int
    created_at: datetime
    references_list: List[PartReferenceResponse] = []

    class Config:
        from_attributes = True

# --- MACHINE SCHEMAS ---
class MachineBase(BaseModel):
    name: str
    machine_number: str
    category: Optional[str] = "General"
    location: Optional[str] = None
    is_small: Optional[bool] = False
    assigned_part_id: Optional[int] = None

class MachineCreate(MachineBase):
    status: Optional[str] = "disponible"

class MachineStatusUpdate(BaseModel):
    status: str

class MachineResponse(MachineBase):
    id: int
    status: str
    created_at: datetime
    assigned_part: Optional[PartResponse] = None

    class Config:
        from_attributes = True

# --- PRODUCTION ITEM SCHEMAS ---
class ProductionItemBase(BaseModel):
    machine_id: Optional[int] = None
    machine_name_manual: Optional[str] = None
    machine_side: Optional[str] = "IZQ"
    
    part_id: Optional[int] = None
    part_reference_manual: Optional[str] = None
    
    quantity_ok: int = 0
    quantity_ko: int = 0
    
    operator_id: Optional[int] = None
    operator_name_manual: Optional[str] = None
    operator_number_manual: Optional[str] = None
    
    is_montaje: bool = False
    is_csl1: bool = False

class ProductionItemCreate(ProductionItemBase):
    pass

class ProductionItemResponse(ProductionItemBase):
    id: int
    machine: Optional[MachineResponse] = None
    part: Optional[PartResponse] = None
    operator: Optional[OperatorResponse] = None

    class Config:
        from_attributes = True

# --- SHIFT SHEET SCHEMAS ---
class ShiftSheetBase(BaseModel):
    production_date: date
    shift_name: str
    supervisor: str
    incidents_notes: Optional[str] = None

class ShiftSheetCreate(ShiftSheetBase):
    items: List[ProductionItemCreate] = []

class ShiftSheetResponse(ShiftSheetBase):
    id: int
    user_id: Optional[int] = None
    created_at: datetime
    items: List[ProductionItemResponse] = []
    user: Optional[UserResponse] = None

    class Config:
        from_attributes = True

class SummaryResponse(BaseModel):
    total_machines: int
    disponibles: int
    en_uso: int
    mantenimiento: int
    total_operators: int
    total_parts: int
    total_sheets: int

class WeeklySnapshotResponse(BaseModel):
    id: int
    user_id: Optional[int] = None
    week_start_date: date
    week_end_date: date
    snapshot_data: str
    created_at: datetime
    user: Optional[UserResponse] = None

    class Config:
        from_attributes = True


class ActiveMontajeBase(BaseModel):
    part_id: int

class ActiveMontajeResponse(ActiveMontajeBase):
    id: int
    part: Optional[PartResponse] = None

    class Config:
        from_attributes = True

class ActiveRevisionBase(BaseModel):
    part_id: int

class ActiveRevisionResponse(ActiveRevisionBase):
    id: int
    part: Optional[PartResponse] = None

    class Config:
        from_attributes = True


class ActiveMachineBase(BaseModel):
    machine_id: int
    part_id: Optional[int] = None

class ActiveMachineResponse(ActiveMachineBase):
    id: int
    machine: Optional[MachineResponse] = None
    part: Optional[PartResponse] = None

    class Config:
        from_attributes = True



