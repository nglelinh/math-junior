---
layout: thtt_article
title: "Nhân một bài thi học sinh giỏi"
slug: "01-nhan-mot-bai-thi-hoc-sinh-gioi"
section: "Chuyên đề"
author: "Hoàng Chúng"
issue: 192
month: "6"
year: 1993
magazine_pages: "1–3"
lang: vi
permalink: /thtt/192/01-nhan-mot-bai-thi-hoc-sinh-gioi/
---

Các bài toán thi học sinh giỏi thường là khó, ở mức độ khác nhau, tùy tầm cỡ cuộc thi. Tuy nhiên, ngay cả kỳ thi toán quốc tế, cũng có bài không quá "dễ sợ" như ta tưởng, nếu ta biết cách "xoay xở" đối với nó. Lấy thí dụ bài sau đây trong kỳ thi toán quốc tế lần thứ 33 (năm 1992) vừa qua.

> **Bài toán 1.** *Cho $9$ điểm trong không gian, trong đó không có $4$ điểm nào nằm trong cùng một mặt phẳng. Tất cả những điểm này được nối nhau từng cặp bằng đoạn thẳng. Mỗi đoạn thẳng được tô màu xanh hoặc màu đỏ hoặc không tô màu. Tìm giá trị nhỏ nhất của $n$ sao cho với mọi cách tô màu $n$ đoạn thẳng tùy ý ta đều tìm được một tam giác có các cạnh cùng màu.*

Đây là một bài toán về *graph* (đồ thị). Nếu bạn chưa có dịp làm quen với lý thuyết graph thì đối với bạn, bài toán có vẻ "lạ", khó thấy sự liên quan đến các kiến thức số học, đại số hay hình học quen thuộc. *Phải suy nghĩ từ đâu để giải bài toán?*

Nhà toán học lỗi lạc D. Hilbert, trong báo cáo ở hội nghị toán học quốc tế năm 1900, khi nêu ra 23 bài toán mà "thế kỷ thứ 19 thách thức thế kỷ thứ 20", đã nói: *"Có lẽ, trong đa số trường hợp chúng ta không tìm được lời giải của một bài toán là bởi vì chúng ta chưa giải được hay chưa giải được trọn vẹn những bài toán **đơn giản và dễ hơn** bài toán đã cho"* (tôi gạch dưới, H. C.).

Chúng ta thử suy nghĩ theo hướng dẫn của Hilbert xem sao. Trong bài toán 1, người ta cho $9$ điểm. Ta xét bài toán với *số điểm ít hơn*:

> **Bài toán 2.** *Cho $k$ điểm trong không gian ($k < 9$), trong đó không có $4$ điểm nào cùng nằm trong một mặt phẳng. Tất cả những điểm này được nối nhau từng cặp bằng đoạn thẳng. Mỗi đoạn thẳng được tô màu xanh hoặc đỏ hoặc không tô màu. Tìm giá trị nhỏ nhất của $n$ sao cho với mọi cách tô màu $n$ đoạn thẳng tùy ý (trong số các đoạn thẳng đã vẽ), ta đều tìm được một tam giác có các cạnh cùng màu.*

Trước hết, chú ý rằng giả thiết "không có $4$ điểm nào cùng nằm trong một mặt phẳng" chỉ có nghĩa là "các đoạn thẳng nối từng cặp điểm đã cho không cắt nhau, ngoài đầu mút chung (nếu có)".

Ta gọi $k$ điểm đã cho là $k$ *đỉnh*, đoạn thẳng nối hai đỉnh gọi là một *cạnh*. Với $k$ đỉnh, ta có tất cả là $\frac{k(k-1)}{2}$ cạnh và số $n$ phải tìm, nếu có, là số $\le \frac{k(k-1)}{2}$.

Ta xét từ giá trị nhỏ nhất của $k$ trở đi.

- **Với $k = 3$:** Bài toán không có lời giải vì đương nhiên có thể tô $3$ cạnh của một tam giác với hai màu khác nhau.

- **Với $k = 4$** (bốn đỉnh $A_1, A_2, A_3, A_4$): Có thể vẽ được tất cả $6$ cạnh. Có thể tô $4$ cạnh liên tiếp $A_1A_2, A_2A_3, A_3A_4, A_4A_1$ bằng một màu (đỏ chẳng hạn), hai đoạn thẳng còn lại bằng màu khác (xanh), lúc đó không có tam giác nào có các cạnh cùng màu (H.1). Bài toán không có lời giải với $k = 4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/figures/h01-k4.svg' | relative_url }}" alt="Hình 1: Đồ thị 4 đỉnh không có tam giác cùng màu">
  <figcaption>Hình 1 ($k = 4$)</figcaption>
</figure>

- **Với $k = 5$** (năm đỉnh $A_1, A_2, A_3, A_4, A_5$): Vẽ được tất cả $\frac{5 \cdot 4}{2} = 10$ cạnh. Có thể tô $5$ cạnh liên tiếp $A_1A_2, A_2A_3, A_3A_4, A_4A_5, A_5A_1$ bằng một màu (đỏ), $5$ cạnh còn lại bằng màu khác (xanh), lúc đó không có tam giác nào có các cạnh cùng màu (H.2). Bài toán cũng không có lời giải với $k = 5$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/figures/h02-k5.svg' | relative_url }}" alt="Hình 2: Đồ thị 5 đỉnh không có tam giác cùng màu">
  <figcaption>Hình 2 ($k = 5$)</figcaption>
</figure>

- **Với $k = 6$:** Vẽ được tất cả $\frac{6 \cdot 5}{2} = 15$ cạnh. Nếu ta cũng tô $6$ cạnh liên tiếp $A_1A_2, A_2A_3, A_3A_4, A_4A_5, A_5A_6, A_6A_1$ bằng cùng một màu (đỏ), các cạnh còn lại được tô màu khác (xanh), thì lúc đó các tam giác $A_1A_3A_5$ và $A_2A_4A_6$ được tô cùng một màu xanh (H.3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/figures/h03-k6-cycle.svg' | relative_url }}" alt="Hình 3: Đồ thị 6 đỉnh với chu trình ngoài màu đỏ và các đường chéo màu xanh">
  <figcaption>Hình 3 ($k = 6$)</figcaption>
</figure>

Có thể chứng minh dễ dàng rằng: **Với $k = 6$ thì với mọi cách tô màu cả $15$ cạnh, ta luôn tìm được một tam giác có các cạnh cùng màu.**

*Thực vậy*, theo giả thiết, một đỉnh bất kỳ ($A_1$) là đầu mút của $5$ cạnh $A_1A_i$ ($i = 2, 3, 4, 5, 6$). Năm cạnh này được tô một trong hai màu, nên phải có ít nhất $3$ cạnh được tô cùng một màu, thí dụ $A_1A_2, A_1A_4, A_1A_6$ được tô cùng màu đỏ. Xét tam giác $A_2A_4A_6$: nếu tam giác này có một cạnh màu đỏ ($A_2A_4$ chẳng hạn) thì ta có một tam giác ($A_1A_2A_4$) có các cạnh cùng màu đỏ (H.4). Nếu ngược lại thì $A_2A_4A_6$ là một tam giác có các cạnh cùng màu xanh (H.5). Trong mọi trường hợp, ta đều có một tam giác có các cạnh cùng màu, đpcm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/figures/h04-k6-red-tri.svg' | relative_url }}" alt="Hình 4: Trường hợp có cạnh A2A4 màu đỏ tạo tam giác đỏ A1A2A4">
  <figcaption>Hình 4</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/figures/h05-k6-green-tri.svg' | relative_url }}" alt="Hình 5: Trường hợp tam giác A2A4A6 cùng màu xanh">
  <figcaption>Hình 5</figcaption>
</figure>

Như vậy, với $k = 6$ thì $n \le 15$. Xét trường hợp $n = 14$, nghĩa là ta không tô màu một cạnh, thí dụ $A_1A_6$. Khi đó, nếu ta tô màu $10$ cạnh qua $5$ đỉnh $A_1, A_2, A_3, A_4, A_5$ như hình 2 (không có tam giác nào có các cạnh cùng màu), rồi tô cạnh $A_6A_i$ cùng màu với cạnh $A_1A_i$ ($i = 2, 3, 4, 5$) ta cũng sẽ không có tam giác nào có các cạnh cùng màu. Hình 6 chứng tỏ yêu cầu của bài toán không được thỏa với $n = 14$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/figures/h06-k6-14edges.svg' | relative_url }}" alt="Hình 6: Cách tô màu 14 cạnh trên 6 đỉnh không có tam giác cùng màu">
  <figcaption>Hình 6 ($k = 6, n = 14$)</figcaption>
</figure>

Tóm lại, **với $k = 6$, ta có $n = 15$**.

- **Xét tiếp với $k = 7$:** Số cạnh tối đa là $\frac{7 \cdot 6}{2} = 21$. Nếu ta chỉ tô màu $20$ cạnh, thí dụ không tô màu $A_1A_7$, thì ta đã tô màu tất cả các cạnh nối từng cặp trong $6$ đỉnh $A_1, A_2, A_3, A_4, A_5, A_6$ (hoặc $A_2, A_3, A_4, A_5, A_6, A_7$); với $15$ cạnh này, dù tô màu cách nào, ta cũng có một tam giác có các cạnh cùng màu. Vậy $n \le 20$.

Nếu $n = 19$, ta có thể lặp lại cách tô màu từ hình 2 sang hình 6 để từ hình 6 sang hình 7, với một điều chú ý: lấy *một đỉnh là đầu mút của $5$ cạnh* (tức là khác $A_1$ và $A_6$ trong hình 6), thí dụ ta lấy $A_5$. Không tô màu $A_7A_5$, còn các cạnh $A_7A_i$ ($i \neq 5$) được tô cùng màu với cạnh $A_5A_i$. Hình 7 chứng tỏ có thể tô màu $19$ cạnh mà không có tam giác nào có các cạnh cùng màu.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/figures/h07-k7-19edges.svg' | relative_url }}" alt="Hình 7: Cách tô màu 19 cạnh trên 7 đỉnh không có tam giác cùng màu">
  <figcaption>Hình 7 ($k = 7, n = 19$)</figcaption>
</figure>

Như vậy, ta đã chứng minh được rằng **với $k = 7$ thì $n = 20$**.

Lập luận trên đây có thể áp dụng cho $k = 8$, rồi $k = 9$. Với $k = 9$, có tối đa $\frac{9 \cdot 8}{2} = 36$ cạnh. Giả sử ta tô màu $33$ cạnh, không tô màu $3$ cạnh *(bản in ghi nhầm là 32 cạnh)*. Xét $3$ đỉnh, mỗi đỉnh là đầu mút của một cạnh ta không tô màu. Như vậy, ta đã tô màu tất cả các cạnh đi qua $6$ đỉnh còn lại và (như đã chứng minh với $k = 6$) dù tô màu cách nào, ta cũng có một tam giác với các cạnh cùng màu. Do đó $n \le 33$.

Hình 8 cho thấy một cách tô màu $32$ cạnh mà không một tam giác nào có các cạnh cùng màu. Chú ý rằng từ hình 7 sang hình 8 có hai bước:
1. Tô màu $6$ cạnh xuất phát từ $A_8$: chọn một đỉnh là đầu mút của $6$ cạnh (phải khác với $A_1, A_6, A_7, A_5$), chẳng hạn $A_4$; không tô màu $A_8A_4$, còn $A_8A_i$ ($i \neq 4$) được tô cùng màu với $A_4A_i$;
2. Tô màu $7$ cạnh xuất phát từ $A_9$: chọn một đỉnh là đầu mút của $7$ cạnh, thí dụ $A_3$; không tô màu $A_9A_3$ rồi tô $A_9A_i$ ($i \neq 3$) cùng màu với $A_3A_i$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/figures/h08-k9-32edges.svg' | relative_url }}" alt="Hình 8: Cách tô màu 32 cạnh trên 9 đỉnh không có tam giác cùng màu">
  <figcaption>Hình 8 ($k = 9, n = 32$)</figcaption>
</figure>

**Bài toán 1 đã giải xong: số $n$ nhỏ nhất phải tìm là $33$.**

Có thể thấy rõ là bài toán được giải nhờ vào một loạt những bài toán *đơn giản và dễ hơn* (đặc biệt là với $k = 5, 6, 7$ điểm). Hơn nữa, từ đó thấy ngay được lời giải với $k = 10$. (Bạn thử xét tiếp: với $k > 10$ thì sao?)

Xin lưu ý rằng: một số bài toán thi học sinh giỏi có thể quy về bài toán 2 trên đây. Thí dụ:

> **Bài toán 2a** *(Thi học sinh giỏi Ba Lan, 1976).* *Cho $6$ điểm trong mặt phẳng, sao cho bất kỳ $3$ điểm nào cũng là đỉnh của một tam giác mà các cạnh có chiều dài khác nhau. Chứng minh rằng cạnh nhỏ nhất của một trong các tam giác đó đồng thời cũng là cạnh lớn nhất của một tam giác khác.*

Ta chỉ việc tô các cạnh của mỗi tam giác bằng hai màu xanh, đỏ, với yêu cầu *cạnh nhỏ nhất được tô màu đỏ*. Như vậy, không có tam giác nào có các cạnh được tô cùng màu xanh. Từ bài toán 2 (với $k = 6$), suy ra rằng phải có một tam giác có các cạnh cùng màu đỏ. Cạnh lớn nhất trong tam giác này, vì là cạnh đỏ, nên phải là cạnh nhỏ nhất trong một tam giác khác.

> **Bài toán 2b.** *Cho $6$ đường thẳng trong không gian, trong đó không có $3$ đường thẳng nào song song, không có $3$ đường thẳng nào đồng quy và không có $3$ đường thẳng nào nằm trong một mặt phẳng. Chứng minh rằng từ $6$ đường thẳng đó bao giờ cũng lấy ra được $3$ đường từng đôi một chéo nhau.*

Bài toán này tương tự bài toán trên, nếu ta cho tương ứng mỗi đường thẳng với một điểm; hai đường thẳng chéo nhau thì hai điểm tương ứng được nối với một cạnh màu đỏ, hai đường thẳng không chéo nhau thì hai điểm tương ứng được nối với một cạnh màu xanh. Từ giả thiết của bài toán, suy ra rằng trong $3$ đường thẳng bất kỳ nào (của $6$ đường thẳng đã cho) cũng có hai đường thẳng chéo nhau.

Trong giả thiết của bài toán 2, nếu yêu cầu mỗi đoạn thẳng được tô màu xanh, đỏ hoặc trắng (một trong ba màu), ta có bài toán tương tự sau đây:

> **Bài toán 3.** *Cho $k$ điểm trong không gian ($k > 4$), trong đó không có $4$ điểm nào nằm trong cùng một mặt phẳng. Tất cả những điểm này được nối nhau từng cặp bằng đoạn thẳng, mỗi đoạn thẳng được tô màu xanh, hoặc đỏ, hoặc trắng. Tìm giá trị nhỏ nhất của $n$ sao cho với mọi cách tô màu $n$ đoạn thẳng tùy ý (trong số các đoạn thẳng đã vẽ), ta đều tìm được một tam giác có các cạnh cùng màu.*

Với $k = 9$, bài toán 3 không có lời giải (không có số $n$ thỏa yêu cầu đề ra): có thể chỉ ra cách tô màu (xanh, đỏ hoặc trắng) cả $36$ cạnh mà không một tam giác nào có các cạnh cùng màu.

Có mối quan hệ khá lý thú sau đây: bài toán 3 rất dễ với $k = 10$. Có thể tô màu tất cả $45$ cạnh (khi $k = 10$) theo quy tắc sau: qua mỗi đỉnh $A_i$ ($i = 1, \dots, 10$), tô *bốn cạnh màu đỏ* là $A_iA_{i+1}, A_iA_{i+4}, A_iA_{i+6}$ và $A_iA_{i+9}$; *bốn cạnh màu xanh* là $A_iA_{i+2}, A_iA_{i+3}, A_iA_{i+7}$ và $A_iA_{i+8}$; *một cạnh màu trắng* là $A_iA_{i+5}$ (tính $i + m$ theo $\bmod 10$, tức là lấy số dư của $i + m$ chia cho $10$, thí dụ $7 + 4 \equiv 1$, $6 + 7 \equiv 3$). Hình 9 chỉ rõ việc tô màu với các cạnh qua $A_1$ (cạnh màu đỏ: nét liền; cạnh màu xanh: nét đứt; cạnh màu trắng: nét chấm). Dễ thấy rằng với cách tô màu đó (cho tất cả $45$ cạnh) không có tam giác nào có các cạnh cùng màu.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/figures/h09-k10-star.svg' | relative_url }}" alt="Hình 9: Quy tắc tô màu 3 màu các cạnh xuất phát từ A1 với k = 10">
  <figcaption>Hình 9 ($k = 10$, các cạnh qua $A_1$)</figcaption>
</figure>

Đến đây, chỉ việc bỏ bớt một đỉnh ($A_{10}$) và bỏ tất cả các cạnh qua đỉnh đó, ta được cách tô màu chứng minh rằng bài toán 3 không có lời giải với $k = 9$. Chú ý rằng trong cách tô màu này chỉ có $4$ cạnh màu trắng (vì đã bỏ một cạnh trắng $A_{10}A_5$), nên đó cũng là *cách tô màu (đỏ hoặc xanh) $32$ cạnh (nối $9$ đỉnh), trong đó không có tam giác nào có các cạnh cùng màu* (H.10, trong đó không nối $4$ cạnh $A_1A_6, A_2A_7, A_3A_8, A_4A_9$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/figures/h10-k9-from-k10.svg' | relative_url }}" alt="Hình 10: Cách tô màu 32 cạnh trên 9 đỉnh suy ra từ k = 10">
  <figcaption>Hình 10 ($k = 9$, không nối $A_1A_6, A_2A_7, A_3A_8, A_4A_9$)</figcaption>
</figure>

Có thể chứng minh rằng cách tô màu trong hình 10 không khác cách tô màu trong hình 8. Nhưng kết quả đó được tìm ra qua hai đường khác nhau: nhờ giải các bài toán đặc biệt đơn giản hơn (với $5, 6, 7$ điểm) hoặc nhờ bài toán tương tự (tô ba màu).

Bài toán 3 sẽ khó hơn nhiều, khi ta cho $k$ một giá trị lớn hơn $10$. *Bạn hãy thử giải bài toán với $k = 19$ (điểm).* Muốn vậy, trước hết có lẽ bạn phải dựa vào kết quả và cách giải bài toán 2, với $k = 6$, để giải bài toán sau:

> **Bài toán 4.** *Cho $17$ điểm trong không gian, trong đó không có $4$ điểm nào nằm trong một mặt phẳng. Chứng minh rằng nếu tô màu đỏ, xanh hoặc trắng tất cả các đoạn thẳng nối từng cặp điểm đã cho thì bao giờ cũng có một tam giác có các cạnh cùng màu.* (Đây là dạng phát biểu khác của một đề thi toán quốc tế năm 1964.)

Để hiểu sâu hơn về các bài toán trên đây, bạn có thể tìm đọc về lý thuyết graph (đồ thị) mà báo Toán học và Tuổi trẻ đã vài lần giới thiệu.
