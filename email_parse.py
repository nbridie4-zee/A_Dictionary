def email_parse(email):
    parts = email.split("@")
    
    return {
        "username": parts[0],
        "domain": parts[1]
    }

print(email_parse("zinhle.ngobeni@gmail.com"))
