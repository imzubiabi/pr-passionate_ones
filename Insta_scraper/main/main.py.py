
from botasaurus.browser import browser, Driver, Wait
from pathlib import Path
import json


print("Welcome to insta scrapper ")

folder = Path("../profiles/User_2/profile.json")

with folder.open("r", encoding = "utf-8") as f:
     session_data = json.load

print(session_data)



line = ""
     
@browser(
        
        profile="User_2",
        tiny_profile=True,
        output= None,
        wait_for_complete_page_load=False
)
def Login_page(page_loading:Driver,link):

    whole_links = []
    seen_links = set()
    if line:
         page_loading.google_get("https://www.instagram.com/it_s_azg/saved/all-posts/")
         page_loading.prompt("When the page is totally loaded press 'ENTER' ")

         # If the page asks for login even after being logged just uncomment this section
         """
         cont = 'div[role="button"][tabindex="0"][aria-label^="Continue"]'
         page_loading.click(cont)

         

         con_pass = input("Password")

         password_field = "input[name='pass']"

         page_loading.prompt("wait")

         page_loading.type(password_field,con_pass)

         page_loading.prompt("L")
         login_btn = page_loading.get_element_with_exact_text("Log in")
         login_btn.click()

         """
     

         
         if page_loading:
            
            page_loading.prompt("double Check")

          
            

            while True:
                 previous_count = len(whole_links)

                 scroll_wait = float(input("ENTER THE INTERVAL TIME BETWEEN SCROLLS"))

                 page_loading.scroll_to_bottom("html")
                 page_loading.sleep(scroll_wait)
                 page_loading.scroll_to_bottom("html")
                 page_loading.sleep(scroll_wait)
                 
                 element = page_loading.select_all("a")
                 print(f"Found {len(element)} tags this pass")
                 
                 page_loading.prompt("IS THE PAGE FULLY LOADED")
                 for tags in element:
                      links = tags.get_attribute("href")
                      
                      if links not in seen_links:
                           cap = tags.select("img")
                           caption = cap.get_attribute("alt") if cap else None
                           whole_links.append({"links": links, "Description": caption})
                           seen_links.add(links)
                           
                 with open("aTags_file.json", "w") as f:
                      json.dump(whole_links, f, indent=4)
                 if len(whole_links) == previous_count:
                      break

             

                
                
    else:
        print(" you are not registered yet")
        print("to register enter your credentials below")

        input1 = input("Enter your Username")
        input2 = input("Enter your password")
        try:
             page_loading.google_get("https://www.instagram.com/", bypass_cloudflare=True)
             if page_loading:
                try:
                      element = page_loading.wait_for_element('input[name="email"]', wait=Wait.LONG)
                      print(element)
                      if element:
                           input1 = page_loading.type("input[name='email']",input1)
                           page_loading.sleep(1.22)
                           page_loading.prompt("F1")
                           input2 = page_loading.type("input[name='pass']",input2)
                           page_loading.prompt("F2")
                           page_loading.sleep(1.22)
                           submit = page_loading.get_all_elements_with_exact_text("Log in")
                           page_loading.prompt("F3")
                           print(submit)
                           if submit:
                                 print(submit)
                                 try:
                                       submit[0].click()
                                       page_loading.prompt("F4")
                                 except:
                                       return "Could not Submit"
                           else:
                                print("We are passed")
                                page_loading.prompt("Final F")

                except TimeoutError:
                    print("I think your internet is slow. Try to make sure ts god speed")
        except TimeoutError:
            print("Bruh")






     
    



     
     
     