import tkinter as tk # مكتبة إنشاء الواجهة الرسومية
from tkinter import scrolledtext, messagebox # أدوات النصوص والرسائل التنبيهية
from torch.distributed  import pipeline
#from transformers import pipeline # المكتبة المسؤولة عن تشغيل نماذج الذكاء الاصطناعي
import io # مكتبة للتعامل مع تدفق البيانات النصية
from contextlib import redirect_stdout # أداة لتحويل مخرجات الكود إلى شاشة البرنامج

# 1. إعداد محرك الذكاء الاصطناعي (يفتح في ثانية لأنه محمل مسبقاً)
print("... يرجى الانتظار")
try:
    coder_ai = pipeline("text-generation", model="Salesforce/codegen-350M-mono")
except Exception as e:
    print(f"خطأ في التحميل : {e}")

# 2. دالة توليد الكود (الزر الأول)
def generate_logic():
    user_input = input_area.get("1.0", tk.END).strip()
    if not user_input:
        messagebox.showwarning("تنبيه", "يرجى كتابة وصف للكود أولاً!")
        return
    
    output_area.delete("1.0", tk.END)
    output_area.insert(tk.END, "--- جاري التفكير في الحل... ---\n")
    root.update()
    
    try:
        # توليد الكود
        response = coder_ai(user_input, max_new_tokens=150, num_return_sequences=1)
        generated_text = response[0]['generated_text']
        
        output_area.delete("1.0", tk.END)
        output_area.insert(tk.END, generated_text)
    except Exception as e:
        output_area.insert(tk.END, f"\nحدث خطأ أثناء التوليد: {e}")

# 3. دالة التشغيل الذكية (الزر الثاني)
def run_generated_code():
    raw_code = output_area.get("1.0", tk.END).strip()
    
    # تنظيف المسافات البادئة (لحل مشكلة Unexpected Indent)
    cleaned_lines = [line.lstrip() for line in raw_code.split('\n') if line.strip() != ""]
    
    run_output_area.delete("1.0", tk.END)
    
    f = io.StringIO()
    with redirect_stdout(f):
        for line in cleaned_lines:
            try:
              
                exec(line)
            except:
                continue 
                
    s = f.getvalue()
    if s:
        run_output_area.insert(tk.END, s)
    else:
      
        try:
            exec('\n'.join(cleaned_lines))
            run_output_area.insert(tk.END, "تم التنفيذ بنجاح")
        except Exception as e:
            run_output_area.insert(tk.END, f"ملاحظة: الكود يحتاج لتنسيق يدوي أو لا يحتوي على أمر طباعة.")

# 4. تصميم الواجهة الرسومية (GUI)
root = tk.Tk()
root.title("بتول - المساعد البرمجي الذكي (Offline AI)")
root.geometry("700x750")
root.configure(bg="#7e446d")

# العنوان الرئيسي
tk.Label(root, text="المساعد البرمجي الذكي (Local LLM)", fg="#bb5ea7", bg="#31032d", font=("Arial", 18, "bold")).pack(pady=10)

# مربع الإدخال
tk.Label(root, text="اكتب وصف المهمة البرمجية هنا:", fg="white", bg="#41042e", font=("Arial", 10)).pack()
input_area = tk.Text(root, height=4, width=70, font=("Consolas", 12), bd=2)
input_area.pack(pady=5)

# الأزرار
btn_frame = tk.Frame(root, bg="#290619")
btn_frame.pack(pady=10)

gen_button = tk.Button(btn_frame, text="1. توليد الكود (AI)", command=generate_logic, bg="#e484ec", fg="white", font=("Arial", 12, "bold"), width=20)
gen_button.grid(row=0, column=0, padx=10)

run_button = tk.Button(btn_frame, text="2. تشغيل المخرجات", command=run_generated_code, bg="#cc7acf", fg="white", font=("Arial", 12, "bold"), width=20)
run_button.grid(row=0, column=1, padx=10)

# مربع الكود المولد
tk.Label(root, text="الكود المولد من الذكاء الاصطناعي:", fg="white", bg="#360728").pack()
output_area = scrolledtext.ScrolledText(root, height=15, width=75, font=("Consolas", 11), bg="#ecf0f1")
output_area.pack(pady=5)

# شاشة النتائج السوداء
tk.Label(root, text="نتائج التنفيذ (Console Output):", fg="white", bg="#3d0427").pack()
run_output_area = scrolledtext.ScrolledText(root, height=6, width=75, font=("Consolas", 11), bg="black", fg="#f0f8f3")
run_output_area.pack(pady=5)

root.mainloop()