document.getElementById("title").addEventListener("input", validate_title);
document.getElementById("content").addEventListener("input", validate_content);
document.getElementById("author").addEventListener("input", validate_author);

function validate_title() {
  let title = document.getElementById("title").value.trim();
  let title_style = document.getElementById("title");
  let warning_title = document.getElementById("warning-title");

  if (title == "" || title.length > 100) {
    warning_title.textContent = "Title must be maximum of 100 characters.";
    title_style.style.border = "2px solid red";
    return false;
  } else {
    warning_title.textContent = "";
    title_style.style.border = "2px solid green";
    return true;
  }
}

function validate_content() {
  let content = document.getElementById("content").value.trim();
  let content_style = document.getElementById("content");
  let warning_content = document.getElementById("warning-content");

  if (content == "" || content.length < 50) {
    warning_content.textContent = "content must be minimum of 50 characters.";
    content_style.style.border = "2px solid red";
    return false;
  } else {
    warning_content.textContent = "";
    content_style.style.border = "2px solid green";
    return true;
  }
}

function validate_author() {
  let author = document.getElementById("author").value.trim();
  let author_style = document.getElementById("author");
  let warning_author = document.getElementById("warning-author");

  if (author == "" || author.length > 50) {
    warning_author.textContent = "content must be maximum of 50 characters.";
    author_style.style.border = "2px solid red";
    return false;
  } else {
    warning_author.textContent = "";
    author_style.style.border = "2px solid green";
    return true;
  }
}

function validateform() {
  valid1 = validate_title();
  valid2 = validate_content();
  valid3 = validate_author();
  return valid1 && valid2 && valid3;
}
