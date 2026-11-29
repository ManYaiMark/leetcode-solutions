class Solution:
    """
    โจทย์: กำหนดจำนวนหิน n ให้ Alice และ Bob ผลัดกันหยิบหิน โดย Alice เริ่มหยิบ 10 ก้อน 
    และในแต่ละรอบผู้เล่นต้องหยิบหินน้อยกว่ารอบก่อนหน้า 1 ก้อน ผู้เล่นที่ไม่สามารถหยิบหินตามจำนวนที่กำหนดจะแพ้ ให้คืนค่า True หาก Alice ชนะ มิฉะนั้นคืนค่า False

    วิธีคิด
    ใช้วิธีการหาแบบ brute-force เพราะจำนวนหินสูงสุดแค่ 50
    ตอนแรกใช้ if > , elif == และก็ else ชึ่งค่อนข้างเสียเวลา
    เลยเปลี่ยนไปใช้ if >= ที่ให้ผลลัพเดียวกัน แต่ใช้การ else เป็นตัวปิดเพื่อส่งคำตอบ
    การย่อ return  ได้ไอเดียมาจาก GPT พึ่งสังเกตตอนที่มันบอกว่าตัวเองใช้ true เพื่อให้ผ่่าน if แต่ไม่ return โดยตรง
    """
    def canAliceWin(self, n: int) -> bool:
        t = n
        for i in range(10,0,-1):
            if t >= i :
                t -= i
            else :
                return i % 2 != 0 
                
            # elif t == i :
            #     if i % 2 == 0 :
            #         return True
            #     else :
            #         return False
            # else :
            #     if i % 2 == 0 :
            #         return False
            #     else :
            #         return True
