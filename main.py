import random 
import time

exercise_schedule = {
    "chest": ["Bench Press" , "Incline Dumbbell press" , "Cable Fly" , "Push Up" , "Dips" , "Butterfly Machine" , "Machine Chest Press" , "Dumbbell Pullover"], 
    "back" : ["Pull Up" , "Lat Pulldown" , "Deadlitf" , "Dumbbell Row" , "Seated Cable Row" , "T-Bar Row" , "Face Pull", "Back Extension"],
    "legs" : ["Squat" , "Leg Press" , "Lunges" , "Calf Raise" , "Leg Extension" , "Hack Squat Machine" , "Romanian Deadlift" , "Hip Adduction"],
} 

print("====>> Random training schedule program <<====") 
print("แต่ละส่วนที่มีให้เลือก: chest, back,  legs")
while True:
 You = input("วันนี้อยากออกกําลังกายส่วนไหน?: ")

 print(f"\nกําลังจัดตารางฝึกสําหรับ '{You}'...")
 time.sleep(1.5)

 if You in exercise_schedule:
    selected_moves = random.sample(exercise_schedule[You], 4)

    print("\n เสร็จเรียบร้อย นี้คือตารางการออกกําลังกายของวันนี้:")
    print("==========================================")

    for i, move in enumerate(selected_moves, 1):
     print(f"ท่าที่ {i}: {move} (4 เซต x 12 ครั้ง)") 

    print("==========================================")
    print(" ลุยเลยGym Bro ")

 else:
    print("\n หาไม่เจอ ลองพิมพ์ใหม่")