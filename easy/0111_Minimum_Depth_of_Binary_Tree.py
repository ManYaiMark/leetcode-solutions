# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    """
    โจทย์: กำหนด Binary Tree root ให้หาความลึกที่น้อยที่สุดจาก Root ไปยัง Leaf Node ที่ใกล้ที่สุด 
    โดยนับจำนวน Node ในเส้นทาง และ Leaf Node ต้องเป็น Node ที่ไม่มีลูกทั้งด้านซ้ายและด้านขวา

    วิธีคิด
    หาทุกรากของ tree แล้ว return ว่าอันไหนน้อยสุด
    หากฝั่งไหนเป็น 0 ก็ return 1 + อีกฝั่ง

    จริงๆมีอีกวิธี ไวกว่าและง่ายกว่าคือ
    ไล่ลงทีละระดับความลึก หากตัวนั้นไม่มีรากอีกก็ return ค่าความลึกนั้นๆไปเลย จะได้ไวกว่า และไม่ต้องวนจนจบ
    """
    def minDepth(self, root: TreeNode | None) -> int:
        def height(root):
            if root is None:
                return 0

            lHeight = height(root.left)
            rHeight = height(root.right)

            if lHeight == 0 :
                return 1 + rHeight

            if rHeight == 0 :
                return 1 + lHeight

            return min(lHeight, rHeight) + 1

        return height(root)