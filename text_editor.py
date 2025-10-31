import tkinter as tk 
from tkinter.filedialog import askopenfilename , asksaveasfilename

def openfile():
    filepath = askopenfilename(
        filetypes=[("Text File","*.txt"),("All Files","*.*")])
    
    if not filepath :
        return 
    
    with open (filepath,"r") as input_file: 
     #with handles the crucial step of closing the file automatically
        txt_edit.delete(1.0,tk.END)
        text = input_file.read()
        txt_edit.insert(tk.END,text)

def savefile():
    
    filepath = asksaveasfilename( 
        defaultextension="txt",
        filetypes=[("Text File","*.txt"),("All Files","*.*")]
        )
    
    if not filepath :
        return 
    
    with open (filepath,"w") as outbut_file: 
        
        text = txt_edit.get(1.0,tk.END)
        outbut_file.write(text)


window = tk.Tk()
window.title(" Almadrasa Text Editor ")
window.rowconfigure(0,minsize=600)
window.columnconfigure(2,minsize=800)

txt_edit = tk.Text(window)
frame_buttons = tk. Frame(window)

btn_open = tk.Button(frame_buttons,text="Open File",command=openfile)
btn_save = tk.Button(frame_buttons,text="Save File",command=savefile)

btn_open.grid(column=1,row=0,sticky="ew",padx=5,pady=5)
btn_save.grid(column=1,row=1,sticky="ew",padx=5)

txt_edit.grid(column=2,row=0,sticky="nsew")
frame_buttons.grid(column=1,row=0,sticky="ns")


window.mainloop()