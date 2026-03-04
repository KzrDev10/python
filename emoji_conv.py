print("Hello in this program you can use :) for happy,:( for sad and ;) for wink")
print("ENter your message")
message  = input(">")

words = message.split(" ")

emoji = {
    ":)" : "😊",
    ":(" : "🙁",
    ";)" : "😉"
}
output =  ""
for word in words:
    output+=emoji.get(word, word)+" "
print(output)