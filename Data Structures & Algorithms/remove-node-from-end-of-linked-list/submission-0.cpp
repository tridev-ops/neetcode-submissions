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
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        ListNode* curr = head;
        int len = 0;

        while (curr != nullptr) {
            curr = curr->next;
            len++;
        }

        int removeIdx = len - n;
        curr = head;
        ListNode* pre = nullptr;

        for (int i = 0; i < removeIdx; i++) {
            pre = curr;
            curr = curr->next;
        }

        if (pre != nullptr) pre->next = curr->next;

        if (removeIdx == 0) head = head->next;

        return head;
    }
};
