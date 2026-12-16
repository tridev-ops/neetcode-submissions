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
    ListNode* reverseList(ListNode* head) {
        vector <int> nums;
        ListNode* node = head;

        while (node != nullptr){
            nums.push_back(node->val);
            node = node->next;
        }

        reverse(nums.begin(), nums.end());

        node = head;
        int i =0;

        while (node != nullptr){
            node->val=nums[i++];
            node = node->next;
        }

        return head;
    }
};
