import os
import uuid
from typing import List, Optional

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from crud import create_blog, delete_blog, get_blog, get_blogs, update_blog
from database import get_db
from schemas import BlogCreate, BlogResponse, BlogUpdate

router = APIRouter(prefix="/blogs", tags=["blogs"])


@router.get("/", response_model=List[BlogResponse], status_code=status.HTTP_200_OK)
def read_blogs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_blogs(db=db, skip=skip, limit=limit)


@router.post("/create", response_model=BlogResponse, status_code=status.HTTP_201_CREATED)
async def create_blog_endpoint(
    title: str = Form(...),
    description: Optional[str] = Form(None),
    image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
):
    image_url = None
    if image is not None:
        ext = os.path.splitext(image.filename)[1]
        filename = f"{uuid.uuid4().hex}{ext}"
        save_path = os.path.join("uploads", filename)
        contents = await image.read()
        with open(save_path, "wb") as f:
            f.write(contents)
        image_url = f"/uploads/{filename}"

    blog_in = BlogCreate(title=title, description=description, image=image_url)
    return create_blog(db=db, blog=blog_in)


@router.get("/{blog_id}", response_model=BlogResponse, status_code=status.HTTP_200_OK)
def read_blog(blog_id: int, db: Session = Depends(get_db)):
    db_blog = get_blog(db=db, blog_id=blog_id)
    if db_blog is None:
        raise HTTPException(status_code=404, detail="Blog not found")
    return db_blog


@router.put("/update/{blog_id}", response_model=BlogResponse, status_code=status.HTTP_200_OK)
async def update_blog_endpoint(
    blog_id: int,
    title: Optional[str] = Form(None),
    description: Optional[str] = Form(None),
    image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
):
    db_blog = get_blog(db=db, blog_id=blog_id)
    if db_blog is None:
        raise HTTPException(status_code=404, detail="Blog not found")

    image_url = None
    if image is not None:
        ext = os.path.splitext(image.filename)[1]
        filename = f"{uuid.uuid4().hex}{ext}"
        save_path = os.path.join("uploads", filename)
        contents = await image.read()
        with open(save_path, "wb") as f:
            f.write(contents)
        image_url = f"/uploads/{filename}"

    blog_in = BlogUpdate(title=title, description=description, image=image_url)
    return update_blog(db=db, db_blog=db_blog, blog=blog_in)


@router.delete("/delete/{blog_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_blog_endpoint(blog_id: int, db: Session = Depends(get_db)):
    db_blog = get_blog(db=db, blog_id=blog_id)
    if db_blog is None:
        raise HTTPException(status_code=404, detail="Blog not found")
    delete_blog(db=db, db_blog=db_blog)
    return None
