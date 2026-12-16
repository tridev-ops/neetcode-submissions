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
    void reorderList(ListNode* head) {
        ListNode *slow = head, *fast = head->next;

        while (fast != nullptr && fast->next != nullptr) {
            slow = slow->next;
            fast = fast->next->next;
        }

        ListNode *curr = slow->next, *pre = nullptr;
        slow->next = nullptr;

        while (curr != nullptr) {
            ListNode* nxt = curr->next;
            curr->next = pre;
            pre = curr;
            curr = nxt;
        }

        ListNode *first = head, *second = pre;
        while (second != nullptr) {
            ListNode *fnxt = first->next, *snxt = second->next;
            first->next = second;
            second->next = fnxt;
            first = fnxt;
            second = snxt;
        }
        // if (first != nullptr) {
            
        // }
    }
};
