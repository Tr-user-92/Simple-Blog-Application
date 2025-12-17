from flask import Flask,request,redirect,url_for,render_template,flash
from helper.db_connection import get_db_connection
app=Flask(__name__)
app.secret_key="asd34!B@Y^%$%^T"


# @app.route("/")
# def index():
#     render_template("create_post.html")


@app.route("/")
@app.route("/create-post",methods=["POST","GET"])
def create_post():
    if request.method=="POST":
        title=request.form["title"].strip()
        content=request.form["content"].strip()
        author=request.form["author"].strip()
        
        errors=[]

         # Empty checks
        if not title:
            errors.append("Title cannot be empty.")
        if not content:
            errors.append("Content cannot be empty.")
        if not author:
            errors.append("Author cannot be empty.")
    
        # Length validations
        if len(title)>100:
            errors.append("Title must be maximum of 100 characters.")
        
        if len(content)<50:
            errors.append("content must be minimum of 50 characters.")
        
        if len(author)>50:
            errors.append("author must be maximum of 50 characters.")
    
    # If errors exist, flash them and reload    
        if errors:
            for e in errors:
                flash(e,"error")
            return render_template("create_post.html",message=errors)
        
        conn=get_db_connection()
        cursor=conn.cursor()
            
        insetQuery="INSERT INTO blog_posts(title,content,author) VALUES(%s,%s,%s)"
        values=(title,content,author)
        cursor.execute(insetQuery,values)
        conn.commit()
        cursor.close()
        conn.close()
    
       # Success message
        flash("Post created successfully!", "success")
        return redirect(url_for('all_posts'))   
        
    return render_template("create_post.html")

@app.route("/posts")
def all_posts():
    conn=get_db_connection()
    cursor=conn.cursor()
    
    cursor.execute("SELECT * FROM blog_posts")
    records=cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template("posts.html",records=records)

@app.route("/post/<int:post_id>")
def single_post(post_id):
    conn=get_db_connection()
    cursor=conn.cursor()
    
    cursor.execute("SELECT * FROM blog_posts WHERE post_id=%s",(post_id))
    result=cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    return render_template("full_single_post.html",result=result)

@app.route("/post-delete/<int:post_id>",methods=["POST"])
def delete_post(post_id):
    
    conn=get_db_connection()
    cursor=conn.cursor()
    
    cursor.execute("DELETE FROM blog_posts WHERE Post_id=%s",(post_id))
    
    conn.commit()
    cursor.close()
    conn.close()
    
    return redirect(url_for("all_posts")) 

@app.route("/edit-post/<int:post_id>",methods=["POST","GET"])
def edit_post(post_id):
    conn=get_db_connection()
    cursor=conn.cursor()
    
    if request.method=="POST":
        title=request.form["title"].strip()
        content=request.form["content"].strip()
        author=request.form["author"].strip()
        
        errors=[]
        
        # Empty checks
        if not title:
            errors.append("Title cannot be empty.")
        if not content:
            errors.append("Content cannot be empty.")
        if not author:
            errors.append("Author cannot be empty.")
    
        # Length validations
        if len(title)>100:
            errors.append("Title must be maximum of 100 characters.")
        
        if len(content)<50:
            errors.append("content must be minimum of 50 characters.")
        
        if len(author)>50:
            errors.append("author must be maximum of 50 characters.")
    
    # If errors exist, flash them and reload    
        if errors:
            cursor.execute("SELECT * FROM blog_posts WHERE post_id=%s", (post_id,))
            post_data=cursor.fetchone()
            cursor.close()
            conn.close()
            for e in errors:
                flash(e,"error")
            return render_template("create_post.html",update_post=post_data)
        
        update_query="""
            UPDATE blog_posts 
            SET title=%s, content=%s, author=%s
            WHERE post_id=%s
        """
        cursor.execute(update_query,(title,content,author,post_id))
        conn.commit()
        
        cursor.close()
        conn.close()
        
        return redirect(url_for("all_posts"))
    
    cursor.execute("SELECT * FROM blog_posts WHERE post_id=%s", (post_id,))
    post_data = cursor.fetchone()
    cursor.close()
    conn.close()
        
    return render_template("create_post.html",update_post=post_data)    


if __name__=="__main__":
    app.run(debug=True,port=8000)
    