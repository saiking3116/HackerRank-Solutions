# [Airport Security 2](https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/airport-security-2/problem?isFullScreen=true)
## Medium
<div class="challenge-body-html"><div class="challenge_problem_statement"><div class="msB challenge_problem_statement_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>Airport security officials have confiscated several item of the passengers at the security check point. All the items have been dumped into a huge box (array). Each item possesses a certain amount of risk[0,1,2]. Here, the risk severity of the items represent an array[] of N number of integer values. The task here is to sort the items based on their levels of risk in the array. The risk values range from 0 to 2.</p>

<p>Example :1</p>

<p>Input :</p>

<p>7  -&gt; Value of N</p>

<p>[1,0,2,0,1,0,2]-&gt; Element of arr[0] to arr[N-1], while input each element is separated by new line.</p>

<p>Output :</p>

<p>0 0 0 1 1 2 2  -&gt; Element after sorting based on risk severity </p>

<p>Example 2:</p>

<p>input : 10  -&gt; Value of N </p>

<p>[2,1,0,2,1,0,0,1,2,0] -&gt; Element of arr[0] to arr[N-1], while input each element is separated by a new line.</p>

<p>Output : </p>

<p>0 0 0 0 1 1 1 2 2 2  -&gt;Elements after sorting based on risk severity.</p>

<p>Explanation:
In the above example, the input is an array of size N consisting of only 0’s, 1’s and 2s. The output is a sorted array from 0 to 2 based on risk severity.</p></div></div></div><div class="challenge_input_format"><div class="msB challenge_input_format_title"><p><strong>Input Format</strong></p></div><div class="msB challenge_input_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>Array size and array elements</p></div></div></div><div class="challenge_constraints"><div class="msB challenge_constraints_title"><p><strong>Constraints</strong></p></div><div class="msB challenge_constraints_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>No Constraints</p></div></div></div><div class="challenge_output_format"><div class="msB challenge_output_format_title"><p><strong>Output Format</strong></p></div><div class="msB challenge_output_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>Execute the given format output</p></div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 0</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">6</span>
<span class="err">2 2 0 0 2 1</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 0</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">0 0 1 2 2 2</span>
</pre></div>
</div></div></div></div>