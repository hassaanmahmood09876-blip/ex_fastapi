from fastapi import FastAPI ,Response ,status,HTTPException,Depends,APIRouter
from sqlalchemy.orm import Session
from typing import List,Optional
from .. import models,schemas,utils,oauth2
from ..database import get_db
from sqlalchemy import func


router = APIRouter(
    prefix="/post",
    tags=['post']
)
# @router.get("/")
# def get_iy():
#      return{'message':'Hello World'}

@router.get("/", response_model=list[schemas.PostOut])
# @router.get("/")
def post_lo(db:Session=Depends(get_db),current_user:int=Depends(oauth2.get_current_user),
            limit:int=10,skip:int=0,search:Optional[str]=""):
    # cursor.execute("""SELECT * FROM posts""")
    # posts=cursor.fetchall()

    # posts=db.query(models.post).filter(models.post.title.contains(search)).limit(limit).offset(skip).all()

    posts=db.query(models.post, func.count(models.Votes.post_id).label("Votes")
                     ).join(models.Votes,models.Votes.post_id==models.post.id,isouter=True).group_by(models.post.id).filter(
                          models.post.title.contains(search)).limit(limit).offset(skip).all()

    
    
    # return [{"post": post, "votes": votes} for post, votes in results]
    return posts






@router.get("/sqlalchemy")
def test_posts(db:Session=Depends(get_db)):

    posts=db.query(models.post).all()
    return{"data": posts}

# post create ho rai ha is ma 

# @app.post("/postapp",status_code=status.HTTP_201_CREATED)
# def post_use(post: post):
#     post_dict=post.dict()
#     post_dict['id']=randrange(1,1000000)
#     my_post.append(post_dict)

#     return {"data": post_dict}

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.post)
def post_use(post: schemas.PostCreate ,db:Session=Depends(get_db),
             current_user:int=Depends(oauth2.get_current_user)):
    # cursor.execute(""" INSERT into posts (title ,content, published) values(%s,%s,%s) returning *""",
    #               (post.title,post.content,post.published))
    # new_post=cursor.fetchone()
    # conn.commit()

    # new_post=models.post(title=post.title,content=post.content,published=post.published)
    print(current_user.email)
    new_post=models.post(user_id=current_user.id,**post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return  new_post


# ye purana ha simple

# @app.get("/postss/{id}")
# def get_post(id: int):
    
#     post=find_post(id)
#     print(post)
#     return{"data": post}    

# @app.get("/postss/{id}")
# def get_post(id: int):
    
#     post=find_post(id)
#     if notosts post:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} Not found")
#     return{"post_detail": post}    


@router.get("/{id}", response_model=schemas.PostOut)
def get_post(id: int,db:Session=Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
    # cursor.execute("""select * from posts where id = %s """, (str(id),))
    # post=cursor.fetchone()
    
    

    # post=db.query(models.post).filter(models.post.id==id).first()
    # print(post)
    post=db.query(models.post, func.count(models.Votes.post_id).label("Votes")
                         ).join(models.Votes,models.Votes.post_id==models.post.id,isouter=True
                                ).group_by(models.post.id).filter(models.post.id==id).first()

    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} Not found")

    
    return post    


@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int,db:Session=Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
    # cursor.execute("""delete from posts where id = %s returning *""", (str(id),))
    # deleted_post=cursor.fetchone()
    # conn.commit()
    
    post_query=db.query(models.post).filter(models.post.id==id)
    
    post=post_query.first()
    
    if post ==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id {id} dose not exists")

    if post.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Not Authorized to perform Required Action")
    
    post_query.delete(synchronize_session=False)
    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)



@router.put("/{id}",response_model=schemas.post)
def update_post(id: int,updated_post: schemas.PostCreate,db:Session=Depends(get_db),
                current_user:int=Depends(oauth2.get_current_user)):
    # cursor.execute("""update posts set title =%s, content=%s , published=%s where id=%s returning *""", (post.title,post.content,post.published,str(id)))
    # updated_post=cursor.fetchone()
    # conn.commit()
    post_query=db.query(models.post).filter(models.post.id==id)
    post=post_query.first()


    if post ==None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                 detail=f"post with id {id} dose not exists")

    if post.user_id != current_user.id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
            detail="Not Authorized to perform Required Action")

    post_query.update(updated_post.dict(),synchronize_session=False)
    db.commit()
    return  post_query.first()
    
