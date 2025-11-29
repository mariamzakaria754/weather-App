# استيراد مكتبة requests لإرسال الطلبات إلى API
import requests
# استيراد مكتبة tkinter لإنشاء واجهة رسومية
import tkinter as tk

# مفتاح API الخاص بك من موقع OpenWeatherMap
api_key ="a24919ca4153e246fb3b5ef4f6186240"

# عنوان واجهة API الخاصة بالطقس
endpoint ="https://api.openweathermap.org/data/2.5/weather"

# دالة لجلب بيانات الطقس عند الضغط على زر "Search"
def get_weather():
    # الحصول على اسم المدينة من المستخدم
    City = ent_cityname.get()
    # التحقق من أن المستخدم قد أدخل اسم مدينة
    if not City:
        print("please, enter the city name")  # طباعة تنبيه إذا لم يتم الإدخال
        return  # إنهاء الدالة في حال عدم وجود إدخال
    
    # إعداد المعاملات المطلوبة لطلب الـ API
    params={
      "q" : City,             # اسم المدينة
      "appid" : api_key,      # مفتاح API
      "units" : "metric"      # استخدام النظام المتري (درجة مئوية)
    }

    # تشكيل الرابط النهائي للطلب
    url=f"{endpoint}?q={City}&appid={api_key}&units=metric" 

    # إرسال الطلب إلى الخادم واستلام الاستجابة
    response =requests.get(url, params=params)

    # التحقق من نجاح الطلب (رمز الاستجابة 200)
    if response.status_code == 200: 
      data= response.json()  # تحويل الاستجابة إلى JSON 
      weather_data ={
        "Description " : data["weather"][0]["description"], "\n" 
                                                                       # Weather description (e.g., "clear sky")
        "Temperature" : f"{data['main']['temp']} °C",  "\n" 
                                                                       # Temperature in Celsius
        "Humidity" :    f"{data['main']['humidity']} %",  "\n" 
                                                                        # Humidity percentage
        "Wind Speed": f"{data['wind']['speed']} km/h",    "\n" 
                                                                        # Wind speed in kilometers per hour
        "Pressure": f"{data['main']['pressure']} hPa",    "\n" 
                                                                        # Atmospheric pressure in hPa
        "Rain Chance": f"{data.get('rain', {}).get('1h', 0)} %"   "\n"        # Rain volume in the last hour (if available), else 0
    }
  # تجميع النص النهائي لعرض البيانات
      result_text = ""
      for label, value in weather_data.items():
            result_text += f"{label} : {value} \n"  # إضافة كل قيمة لسطر جديد في النص

      # عرض البيانات في واجهة المستخدم
      result_label.config(text= result_text )
    else:
        # في حال عدم العثور على المدينة أو حدوث خطأ آخر
        result_label.config(text= "There is an error, the city was not found!" )

# إنشاء نافذة التطبيق
window = tk.Tk()
window.title("Weather Forecast")       # تعيين عنوان النافذة
window.geometry("400x250")             # تحديد حجم النافذة

# إنشاء إطار يحتوي على عناصر الإدخال والنتيجة
frame = tk.Frame(window, padx=20, pady=20)
frame.pack()

# تسمية حقل إدخال المدينة
lbl_city = tk.Label(master = frame, text= "Location:", font=("Arial", 12, "bold"))
lbl_city.grid(row=0, column=0, sticky="w")

# حقل إدخال اسم المدينة
ent_cityname =tk.Entry(master = frame)
ent_cityname.grid(row=0, column=1, padx=5, pady=5)

# زر "Search" لاستدعاء دالة get_weather
btn_getweather = tk.Button( master = frame, text ="Search", command=get_weather)
btn_getweather.grid(row=0, column=2, padx=10)

# تسمية لعرض نتائج الطقس المستخرجة
result_label = tk.Label(master = frame, text="",font=("Arial", 12, "bold"), justify="left", anchor="w")
result_label.grid(row=1, column=0, columnspan=3, pady=20,padx=20)

# بدء تشغيل واجهة التطبيق
window.mainloop()

