---
layout: thtt_article
title: "Vật lý học giúp giải toán hình học"
slug: "01-vat-ly-hoc-giup-giai-toan-hinh-hoc"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Hoàng Chúng"
issue: 105
month: "11–12"
year: 1978
magazine_pages: "1–4"
lang: vi
permalink: /thtt/105/01-vat-ly-hoc-giup-giai-toan-hinh-hoc/
---

Trong khi học toán, các bạn đã thấy vai trò to lớn của toán học đối với các khoa học khác; mỗi chúng ta đã nhiều lần hứng thú trước những ứng dụng phong phú, bất ngờ của toán học trong việc giải quyết những vấn đề của vật lý học, hóa học, sinh học, v.v... Tuy nhiên, một số bạn thường ít thấy, ít nghĩ đến tác dụng ngược lại của các khoa học khác đối với toán học; các khoa học khác không chỉ đặt ra những vấn đề mà toán học phải giải quyết và qua đó thúc đẩy toán học phát triển, mà các qui luật, các phương pháp của các khoa học khác có khi còn trực tiếp giúp giải quyết những bài toán hóc búa trong toán học nữa.

Sau đây, xin nêu thí dụ về việc giải một bài toán hình học khó nhờ sử dụng một định luật của vật lý học.

1) Trong các bài toán lý thú về cắt và ghép hình đã được nhiều người quan tâm từ lâu, có bài toán:

*Cắt một hình chữ nhật cho trước ra thành một số hữu hạn hình vuông đôi một không bằng nhau.*

Trong bài toán này, nếu bỏ điều kiện «các hình vuông được cắt ra phải đôi một không bằng nhau» thì ta có một bài toán rất tầm thường. Hình chữ nhật có cạnh là $5$ và $3$ đơn vị chẳng hạn, có thể cắt ra thành $15$ hình vuông *bằng nhau* (có cạnh bằng đơn vị), hoặc thành $4$ hình vuông: một hình có cạnh bằng $3$ đơn vị, một hình có cạnh bằng $2$ đơn vị và hai hình vuông *bằng nhau*, mỗi hình có cạnh bằng đơn vị (hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1: Hình chữ nhật 5x3 chia thành 4 hình vuông cạnh 3, 2, 1, 1">
  <figcaption>Hình 1</figcaption>
</figure>

Điều kiện «các hình vuông đôi một không bằng nhau» làm cho bài toán trên đây trở thành một bài toán *rất khó*. Trong một thời gian, nhiều nhà toán học cho rằng bài toán không có lời giải (nghĩa là không thể cắt bất cứ hình chữ nhật nào ra thành một số hữu hạn hình vuông đôi một không bằng nhau), nhưng không chứng minh được điều đó.

Tuy nhiên, đến năm 1925, người ta nêu được một thí dụ đầu tiên về một hình chữ nhật có thể cắt ra thành một số hữu hạn hình vuông không bằng nhau: hình chữ nhật có các cạnh là $32$ và $33$ đơn vị, có thể cắt ra thành $9$ hình vuông có cạnh là $1, 4, 7, 8, 9, 10, 14, 15, 18$ (hình 5). Sau đó, người ta tìm thấy rất nhiều thí dụ khác nữa về những hình chữ nhật có thể cắt ra thành $10, 11, 12, 13$ hình vuông đôi một khác nhau. Và bài toán đề ra đã được giải quyết về cơ bản với việc chứng minh được định lý (năm 1940): *Một hình chữ nhật có thể cắt được ra thành một số hữu hạn hình vuông đôi một không bằng nhau khi và chỉ khi hình chữ nhật có các cạnh thông ước với nhau (tức là tỉ số giữa các cạnh là một số hữu tỉ).*

2) Một điều bất ngờ và lý thú là bài toán trên đây, trong trường hợp số hình vuông được cắt ra không quá lớn, đã được giải một cách khá đơn giản bằng cách sử dụng một định luật của vật lý học: **định luật Kia-sốp (Kirchhoff)** trong điện học.

Nội dung của định luật Kia-sốp có thể trình bày một cách sơ lược như sau: Xét một mạng điện, gồm một số điện trở, mắc như trong hình 2 chẳng hạn; dòng điện đi vào mạng ở $A$ và đi ra từ $B$; trên mạng chỉ có điện trở, không có nguồn phát điện phụ. Trên mạng điện như vậy, có các *đỉnh* (như $A, a, b, c\dots$) và các *mạch kín* (như $AabcA$). Đối với một mạch kín, ta có thể đi một vòng trên đó bằng cách xuất phát từ một đỉnh và qua tất cả các điện trở của mạch, mỗi điện trở chỉ một lần, và trở lại được đỉnh xuất phát ban đầu. Với một số điều kiện nhất định, cường độ các dòng điện $i_1, i_2, i_3\dots$ đi qua các điện trở trên mạng được xác định bằng *hệ thống phương trình Kia-sốp* như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2: Mạng điện 7 điện trở minh họa định luật Kirchhoff">
  <figcaption>Hình 2</figcaption>
</figure>

a) Tại mỗi đỉnh của mạng điện tổng đại số các cường độ dòng điện là bằng $0$ (ta qui ước coi dòng điện đi đến đỉnh đó là dương và đi ra từ đỉnh đó là âm). Trên hình 2, ta có:

- đối với đỉnh $a$: $i_1 - i_3 - i_4 = 0$
- đối với đỉnh $b$: $i_3 - i_5 - i_7 = 0$
- đối với đỉnh $c$: $i_2 - i_5 - i_6 = 0$

b) Trên mỗi mạch kín tổng đại số các cường độ dòng điện là bằng $0$ (ta qui ước đi một vòng trên mạch kín theo chiều nào đó, và coi dòng điện theo chiều đó là dương và theo chiều ngược lại là âm). Chẳng hạn:

- trên mạch $AabcA$: $i_1 + i_3 - i_5 - i_2 = 0$
- trên mạch $abBa$: $i_3 + i_7 - i_4 = 0$
- trên mạch $cbBc$: $i_5 + i_7 - i_6 = 0$.

3) Người ta chứng minh rằng: mỗi mạng điện như trên đây tương ứng với một cách cắt một hình chữ nhật nào đó ra thành nhiều hình vuông (có thể không phải đôi một khác nhau); cường độ dòng điện qua mỗi điện trở của mạng tương ứng với chiều dài cạnh của hình vuông được cắt ra từ hình chữ nhật.

Ta thử áp dụng kết quả trên đây để giải bài toán: tìm cách cắt một hình chữ nhật ra thành $9$ hình vuông.

Ta xây dựng một mạng điện gồm $9$ điện trở như trong hình 3 và xác định các cường độ dòng điện $i_1, i_2, \dots, i_9$ nhờ hệ thống phương trình Kia-sốp. Ta có hệ $8$ phương trình:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-01-h3.svg' | relative_url }}" alt="Hình 3: Mạng điện 9 điện trở với các dòng điện i1 đến i9">
  <figcaption>Hình 3</figcaption>
</figure>

$$\begin{aligned}
i_1 - i_3 - i_4 &= 0 && (\text{đỉnh } a) \\
i_2 - i_5 - i_6 &= 0 && (\text{đỉnh } b) \\
i_4 + i_5 - i_7 - i_8 &= 0 && (\text{đỉnh } c) \\
i_3 + i_7 - i_9 &= 0 && (\text{đỉnh } d) \\
i_1 + i_4 - i_5 - i_2 &= 0 && (\text{mạch kín } AacbA) \\
i_3 - i_7 - i_4 &= 0 && (\text{mạch kín } adca) \\
i_5 + i_8 - i_6 &= 0 && (\text{mạch kín } cBbc) \\
i_7 + i_9 - i_8 &= 0 && (\text{mạch kín } cdBc)
\end{aligned}$$

(Ta có thể xét thêm một mạch kín nữa, mạch $AadcbA$ chẳng hạn, để có một phương trình thứ chín, nhưng dễ thấy rằng phương trình này chỉ là hệ quả của các phương trình trong hệ trên mà thôi).

Giải hệ phương trình trên đây, với giả thiết $i_1$ là đã biết, ta được:

$$\begin{aligned}
i_2 &= \frac{18}{15} i_1, & i_3 &= \frac{8}{15} i_1, & i_4 &= \frac{7}{15} i_1, \\
i_5 &= \frac{4}{15} i_1, & i_6 &= \frac{14}{15} i_1, & i_7 &= \frac{1}{15} i_1, \\
i_8 &= \frac{10}{15} i_1, & i_9 &= \frac{9}{15} i_1.
\end{aligned}$$

Hệ có vô số nghiệm. Lấy $i_1 = 15$, ta được một nghiệm của hệ bằng các số nguyên đôi một khác nhau như sau:

$$i_1 = 15,\quad i_2 = 18,\quad i_3 = 8,\quad i_4 = 7,\quad i_5 = 4,$$
$$i_6 = 14,\quad i_7 = 1,\quad i_8 = 10,\quad i_9 = 9.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-01-h4.svg' | relative_url }}" alt="Hình 4: Mạng điện 9 điện trở với nghiệm nguyên">
  <figcaption>Hình 4</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-01-h5.svg' | relative_url }}" alt="Hình 5: Hình chữ nhật 32x33 cắt thành 9 hình vuông đôi một không bằng nhau">
  <figcaption>Hình 5</figcaption>
</figure>

Từ cường độ dòng điện qua các điện trở của mạng điện (hình 4), ta có được một cách cắt hình chữ nhật ra thành $9$ hình vuông đôi một không bằng nhau như trong hình 5. Hình chữ nhật này phải có hai cạnh theo tỉ lệ $32 : 33$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-01-h6.svg' | relative_url }}" alt="Hình 6: Mạng điện 9 điện trở thứ hai cho cách cắt hình chữ nhật 61x69">
  <figcaption>Hình 6</figcaption>
</figure>

Nếu vẽ một mạng điện khác, cũng gồm có $9$ điện trở, như trong hình 6, thì hệ thống phương trình Kia-sốp cho ta một nghiệm với các giá trị nguyên (ghi trên hình 6) và từ đó, ta có một cách cắt hình chữ nhật có cạnh bằng $61$ và $69$ đơn vị ra thành $9$ hình vuông có cạnh là: $2, 5, 7, 9, 16, 25, 28, 33, 36$ (đề nghị bạn đọc căn cứ vào hình 6 để vẽ cách cắt tương ứng).

Bằng phương pháp trên đây, có thể chứng minh rằng: ngoài hai cách cắt như trên hình 5 và tương ứng với hình 6, *không có cách nào khác nữa* để cắt một hình chữ nhật ra thành $9$ hình vuông đôi một không bằng nhau. Mặt khác, có thể chứng minh rằng: *một hình chữ nhật không thể cắt ra thành một số ít hơn $9$ hình vuông đôi một không bằng nhau.*

Các bạn hãy vẽ những mạng điện gồm $5, 6, 7, 8, 9$ điện trở để kiểm tra lại kết quả trên đây, hoặc vẽ những mạng điện gồm $10, 11, 12\dots$ điện trở để tìm những cách cắt hình chữ nhật ra thành $10, 11, 12\dots$ hình vuông đôi một không bằng nhau. Chẳng hạn nếu vẽ mạng điện như trong hình 7, bạn có một cách cắt hình chữ nhật ra thành $10$ hình vuông đôi một không bằng nhau như trong hình 8.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-01-h7.svg' | relative_url }}" alt="Hình 7: Mạng điện 10 điện trở">
  <figcaption>Hình 7</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-01-h8.svg' | relative_url }}" alt="Hình 8: Hình chữ nhật 47x65 cắt thành 10 hình vuông đôi một không bằng nhau">
  <figcaption>Hình 8</figcaption>
</figure>

Qua thí dụ trên, người viết bài này xin lưu ý các bạn trẻ một điều sau đây: trong việc học tập, các bạn cần quan tâm sử dụng những kiến thức và phương pháp của môn học này vào các môn học khác, luyện tập vận dụng một cách tổng hợp những hiểu biết của mình để giải quyết những vấn đề được đặt ra. Đó là một cách học thông minh và sáng tạo.
