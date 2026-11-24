class Solution:
    """
    โจทย์: กำหนดอาร์เรย์จำนวนเต็มบวก nums ให้หา subarray ที่ยาวที่สุดซึ่งผลคูณของสมาชิกทั้งหมด เท่ากับ LCM ของสมาชิกทั้งหมดคูณกับ GCD ของสมาชิกทั้งหมด แล้วคืนค่าความยาวของ subarray นั้น

    วิธีคิด
    ตอนแรกหา subarray แล้ว sort len แล้วค่อย loop หา ใช้เวลานานกว่าจะได้ครบ
    เลยเปลี่ยนเป้นการหาค่าตั้งแต่อยู่ใน loop ที่หา subarray
    """
    def maxLength(self, nums: List[int]) -> int:
        mn = 0
        # res = []
        k = len(nums)

        def find_gcd(x,y):
            while(y):
                x ,y = y, x % y 
            return x

        def find_lcm(a, b):
            product = a * b
            return product // find_gcd(a, b)

        for i in range(k):
            gcd = 0
            lcm = 1
            prod = 1
            for j in range(i,k):
                prod *= nums[j]
                gcd = find_gcd(gcd, nums[j])
                lcm = find_lcm(lcm, nums[j])
                # res.append(nums[i:j])
                if prod == gcd * lcm :
                    mn = max(j-i+1,mn)
        return mn"
