class Solution:
    """
    โจทย์: กำหนด String s ที่ประกอบด้วยตัวอักษร a และ b เท่านั้น 
    ให้ตรวจสอบว่า a ทุกตัวปรากฏก่อน b ทุกตัวหรือไม่ หากใช่ให้คืนค่า True มิฉะนั้นให้คืนค่า False

    วิธีคิด
    ข้อนี้แอบงงว่าจะทำยังไงในตอนแรก คิดมากไปยังกับ mid
    พอมาสังเกตุดีๆ เราสามารถเทียบค่า str ได้ เลยใช้การเทียบค่า น่าจะง่ายกว่า
    """
    def checkString(self, s: str) -> bool:
        n = len(s)
        if n == 1 :
            return True
        for i in range(1,n):
            if s[i-1] > s[i] :
                return False
        return True