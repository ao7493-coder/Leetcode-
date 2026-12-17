#include <stdlib.h>

/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* removeNthFromEnd(struct ListNode* head, int n) {
    // Dummy node on the stack to simplify edge cases (e.g., removing the head node)
    struct ListNode dummy;
    dummy.val = 0;
    dummy.next = head;

    struct ListNode* fast = &dummy;
    struct ListNode* slow = &dummy;

    // Advance fast pointer by n + 1 steps to create a gap of (n + 1)
    for (int i = 0; i <= n; i++) {
        fast = fast->next;
    }

    // Move both fast and slow until fast reaches the end
    while (fast != NULL) {
        fast = fast->next;
        slow = slow->next;
    }

    // slow->next is now the nth node from the end
    struct ListNode* nodeToDelete = slow->next;
    slow->next = slow->next->next;
    free(nodeToDelete); // Free the deleted node's memory

    return dummy.next;
}