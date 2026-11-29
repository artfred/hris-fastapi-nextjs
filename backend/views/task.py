from fastapi import APIRouter, HTTPException, Depends
from app.database import get_async_db
from models.task import TaskModel as Model
from schemas.task import TaskSchema
from typing import List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select


router = APIRouter(prefix="/api/task", tags=["Roles"])


@router.post("/add/", response_model=dict)
async def add(
    schema_data: TaskSchema,
    db: AsyncSession = Depends(get_async_db),
):
    new_data = Model(
        name=schema_data.name,
        description=schema_data.description,
    )
    db.add(new_data)

    await db.commit()
    await db.refresh(new_data)

    return {
        "id": new_data.id,
        "name": new_data.name,
        "description": new_data.description
    }


@router.get("/all/", response_model=List[Dict[str, Any]])
async def all(
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(select(Model))
    data = result.scalars().all()

    return [{"id": i.id, "name": i.name, "description": i.description} for i in data]


@router.get("/view/{view_id}", response_model=dict)
async def view(
    view_id: int, 
    db: AsyncSession = Depends(get_async_db), 
):
    result = await db.execute(select(Model).filter(Model.id == view_id))
    data = result.scalar()

    if data is None:
        raise HTTPException(status_code=404, detail="Role not found")

    return {
        "id": data.id,
        "name": data.name,
        "description": data.description
    }


@router.put("/update/{edit_id}", response_model=dict)
async def update(
    edit_id: int,
    schema_data: TaskSchema,
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(select(Model).filter(Model.id == edit_id))
    data = result.scalar()

    if data is None:
        raise HTTPException(status_code=404, detail="Role not found")

    data.name = schema_data.name
    data.description = schema_data.description
    data.permissions = schema_data.permissions

    await db.commit()
    await db.refresh(data)

    return {
        "id": data.id,
        "name": data.name,
        "description": data.description
    }


@router.delete("/delete/{delete_id}", response_model=dict)
async def delete(
    delete_id: int,
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(select(Model).filter(Model.id == delete_id))
    data = result.scalar()

    if data is None:
        raise HTTPException(status_code=404, detail="Role not found")

    await db.delete(data)
    await db.commit()

    return {"message": "Role deleted successfully"}

