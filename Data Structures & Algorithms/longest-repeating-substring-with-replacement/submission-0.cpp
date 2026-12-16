class Solution {
   public:
    int characterReplacement(string s, int k) {
        int fq[26] = {0};
        int ans = 0, i = 0, max_fq = 0;

        for (int j = 0; j < s.size(); j++) {
            fq[s[j] - 'A']++;

            max_fq = max(max_fq, fq[s[j] - 'A']);

            if ((j - i + 1) - max_fq > k) fq[s[i++] - 'A']--;

            ans = max(ans, j - i + 1);
        }
        return ans;
    }
};
