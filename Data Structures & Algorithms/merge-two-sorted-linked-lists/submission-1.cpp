/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
   public:
    ListNode* mergeTwoLists(ListNode* l1, ListNode* l2) {
        ListNode* head = nullptr;
        ListNode* pre = nullptr;
        ListNode* curr = nullptr;

        while (l1 != nullptr && l2 != nullptr) {
            if (l1->val < l2->val) {
                curr = l1;
                l1 = l1->next;
            } else {
                curr = l2;
                l2 = l2->next;
            }
            if (pre != nullptr) pre->next = curr;
            if (head == nullptr) head = curr;
            pre = curr;
        }

        if (l1 != nullptr) {
            if (pre != nullptr) pre->next = l1;
            else head = l1; // If one list was entirely empty from the start
        } else if (l2 != nullptr) {
            if (pre != nullptr) pre->next = l2;
            else head = l2;
        }
        return head;
    }
};
