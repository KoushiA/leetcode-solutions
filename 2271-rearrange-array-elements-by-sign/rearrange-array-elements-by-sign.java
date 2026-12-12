class Solution {
    public int[] rearrangeArray(int[] nums) {
        int n=nums.length/2;
        int pos[]=new int[n];
        int neg[]=new int[n];
        int i=0;
        int j=0;
        for(int x:nums){
            if(x>0){
                pos[i]=x;
                i++;
            }
            else{
                neg[j]=x;
                j++;
            }
        }
        for(int k=0;k<nums.length;k++){
            if(k%2==0){
                nums[k]=pos[n-i];
                i--;
            }
            else{
                nums[k]=neg[n-j];
                j--;
            }
        }
        return nums;
    }
}