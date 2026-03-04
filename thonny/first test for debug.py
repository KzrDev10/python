f_name = input("Whats your first name: ")
l_name = input("Whats your last name: ")

def format_name(f_name,s_name):
    f_name = f_name.title()
    s_name =s_name.title()
    print(f_name,s_name)

format_name(f_name=f_name,s_name=l_name)
