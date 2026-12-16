class Solution {
public:
    double findMedianSortedArrays(vector<int>& nums1, vector<int>& nums2) {
        int n = nums1.size(), m = nums2.size();
        int total = n + m;
        int half = total / 2;

        int i = 0, j = 0;
        int curr = 0, prev = 0;

        // Iterate up to the middle point of the combined arrays
        for (int count = 0; count <= half; count++) {
            prev = curr; // Keep track of the previous element for even totals
            
            // Move the pointer that points to the smaller element, 
            // making sure we don't go out of bounds.
            if (i < n && (j >= m || nums1[i] <= nums2[j])) {
                curr = nums1[i];
                i++;
            } else {
                curr = nums2[j];
                j++;
            }
        }

        // If even, average the middle two elements. If odd, grab the middle one.
        if (total % 2 == 0) {
            return (double)(prev + curr) / 2.0;
        } else {
            return curr;
        }
    }
};