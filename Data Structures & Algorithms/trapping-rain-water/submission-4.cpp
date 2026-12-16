class Solution {
public:
    int trap(vector<int>& h) {
        int water = 0, n = h.size(), l = 0, r = n - 1, lMax = 0, rMax = 0;

        while (l < r) {
            lMax = max(lMax, h[l]);
            rMax = max(rMax, h[r]);

            if (lMax < rMax)
                water += lMax - h[l++];
            else
                water += rMax - h[r--];
        }

        return water;
    }
};