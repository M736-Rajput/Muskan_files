import pywhatkit
import time
volunteers={
    "+9911410827"
}
def send_bulk(msg):
    for num in volunteers:
        pywhatkit.sendwhatmsg_instantly(num,msg)
        time.sleep(10)
send_bulk("mission muskurana\nsmile pl!")
