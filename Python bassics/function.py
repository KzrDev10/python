#learning functions 1
# def greetings(first_name,last_name):
#      print(f'Hello {first_name} {last_name}')
#      print("Welcome to the world of functions")




# greetings("Michael","Kaiser")

# def square(number):
#      return number*number

# result  = square(3)
# print(square(3))# or print(result)


def emoji_conv(message):
    words = message.split(" ")
    emoji = {
    ":)" : "😊",
    ":(" : "🙁",
    ";)" : "😉"
    }
    output =  ""
    for word in words:
        output+=emoji.get(word, word)+" "
    return output

message = input(">")
print(emoji_conv(message))
        