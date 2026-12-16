class Solution {
   public:
    string minWindow(string s, string t) {
        unordered_map<char, int> fq1;
        unordered_map<char, int> fq2;

        for (char ch : t) fq1[ch]++;

        int i = 0;
        int j = 0;

        int required = fq1.size();
        int formed = 0;

        int minLen = INT_MAX;
        int startIdx = -1;

        while (j < s.size()) {
            int ch = s[j];
            fq2[ch]++;

            if (fq1.count(ch) && fq1[ch] == fq2[ch]) formed++;

            while (i <= j && formed == required) {
                int currentLen = j - i + 1;
                if (currentLen < minLen) {
                    minLen = currentLen;
                    startIdx = i;
                }

                int removedCh = s[i];
                fq2[removedCh]--;

                if (fq1.count(removedCh) && fq1[removedCh] > fq2[removedCh]) formed--;

                i++;
            }
            j++;
        }
        return startIdx == -1 ? "" : s.substr(startIdx, minLen);
    }
};
