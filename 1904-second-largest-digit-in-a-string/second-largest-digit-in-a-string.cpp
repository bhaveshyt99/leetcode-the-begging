class Solution {
public:
    int secondHighest(string s) {

        vector<int> nums;

        for (char ch : s) {

            if (isdigit(ch)) {

                int digit = ch - '0';

                if (find(nums.begin(), nums.end(), digit) == nums.end()) {
                    nums.push_back(digit);
                }
            }
        }

        sort(nums.begin(), nums.end(), greater<int>());

        if (nums.size() >= 2) {
            return nums[1];
        }

        return -1;
    }
};