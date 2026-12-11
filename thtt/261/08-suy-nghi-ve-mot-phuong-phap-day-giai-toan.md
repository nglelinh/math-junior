---
layout: thtt_article
title: "Suy nghĩ về một phương pháp dạy giải toán"
slug: "08-suy-nghi-ve-mot-phuong-phap-day-giai-toan"
section: "Diễn đàn dạy và học toán"
author: "Nguyễn Thái Hòe (Nguyên GV khối chuyên toán ĐHSP Vinh)"
issue: 261
month: "03"
year: 1999
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/261/08-suy-nghi-ve-mot-phuong-phap-day-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/261/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Sau mấy chục năm dạy toán, suy ngẫm lại tôi vẫn khẳng định rằng: *"phương pháp dạy giải toán theo yêu cầu của phương pháp tìm lời giải có nhiều ưu điểm và phát huy tác dụng tốt cho nhiều loại đối tượng"*.

Dạy toán theo yêu cầu của phương pháp tìm lời giải các bài toán gồm 2 nội dung:
- a. Dạy cách tìm lời giải của bài toán.
- b. Dạy cách giải bài toán.

Vai trò của người thầy giáo chủ yếu và quyết định ở khâu hướng dẫn tìm lời giải; thầy giáo phải dự kiến được các hướng giải và phân tích nên chọn hướng nào. Tiếp theo cần đưa ra một số đề toán giúp học sinh luyện tập khả năng tìm lời giải. Có thể khẳng định rằng: nếu không làm tốt công việc đó thì vai trò người thầy sẽ rất hạn chế.

Xin minh họa qua các ví dụ.

### Bài toán 1 *(Đề 103 đề thi vào đại học)*

Cho $x, y$ thỏa mãn điều kiện $\begin{cases} 0 \le x \le 3 \\ 0 \le y \le 4. \end{cases}$ Tìm giá trị lớn nhất của:
$$u = (3 - x)(4 - y)(2x + 3y).$$

**Phần hướng dẫn tìm lời giải** *(H: hỏi, TL: trả lời)*:

- **H1** *(Giúp học sinh định hướng đường lối giải)*: Có thể dùng bất đẳng thức nào để tìm $u$ lớn nhất?
- **TL1:** Dùng bất đẳng thức Côsi:
  $$A \cdot B \cdot C \le \left(\frac{A + B + C}{3}\right)^3 \quad (*) \quad \text{với } A, B, C \ge 0.$$
- **H2** *(Giúp học sinh chọn phương án giải)*: Hãy áp dụng trực tiếp bất đẳng thức $(*)$ xem đã tìm được $\max u$ chưa?
- **TL2:** $A + B + C = x + 2y + 7$ không phải là hằng số, cụ thể ta thu được:
  $$u \le \left(\frac{x + 2y + 7}{3}\right)^3.$$
  Dấu bằng xảy ra khi $3 - x = 4 - y = 2x + 3y$, suy ra $x = 0$ và $y = 1 \Rightarrow u \le 27$ $(1)$.
- **H3** *(Giúp học sinh phát hiện trở ngại)*: Hãy tìm giá trị lớn nhất của $V = x + 2y + 7$ và xét xem bài toán có đến kết quả không? Nếu không thì xuất hiện trở ngại gì?
- **TL3:** Ta có $u \le 216$ và dấu bằng xảy ra khi $x = 3$ và $y = 4$ $(2)$. Trở ngại đã xuất hiện khi hai dấu đẳng thức trong bất đẳng thức $(1)$ và $(2)$ không xảy ra đồng thời, do đó chưa kết luận được về $u$ lớn nhất.
- **H4** *(Tìm phương án khắc phục)*: Hãy suy nghĩ xem có thể biến đổi $u$ về dạng mới sao cho $A + B + C$ tương ứng là hằng số được không? Chỉ rõ cách biến đổi.
- **TL4:** Nhằm làm mất cả $x$ và $y$ trong tổng dạng $A + B + C$ ta biến đổi:
  $$u = \frac{1}{2}(6 - 2x) \cdot \frac{1}{3}(12 - 3y) \cdot (2x + 3y) = \frac{1}{6}(6 - 2x)(12 - 3y)(2x + 3y).$$
  Khi đó ta có:
  $$u \le \frac{1}{6}\left(\frac{18}{3}\right)^3 = 36,$$
  dấu bằng xảy ra khi $6 - 2x = 12 - 3y = 2x + 3y \Leftrightarrow \begin{cases} x = 0 \\ y = 2. \end{cases}$
  Vậy giá trị lớn nhất của $u$ là $36$, đạt được khi $\begin{cases} x = 0 \\ y = 2. \end{cases}$ *(Bản in gốc ghi nhầm "nhỏ nhất".)*

**Vài lời về cách hướng dẫn tìm lời giải:**
1. Nếu hướng dẫn học sinh giải ngay từ chỗ biến đổi hàm $u = \dfrac{1}{6}(6 - 2x)(12 - 3y)(2x + 3y)$ thì sẽ gặp vô số câu hỏi: Tại sao không áp dụng trực tiếp vào hàm $u$ ở dạng đã cho, v.v... Thực hiện cách hướng dẫn trên thì chẳng những ta có được lời giải của bài toán này mà còn củng cố được rất nhiều điều cơ bản về kiến thức lí thuyết và phương pháp giải toán.
2. Ngoài ra người thầy giáo cần phải sáng tạo ra nhiều loại toán nhằm mục đích rèn luyện khả năng tìm lời giải.

### Bài toán 2
Chứng minh bất đẳng thức Bunhiacôpxki:
$$(a_1 b_1 + a_2 b_2 + \dots + a_n b_n)^2 \le (a_1^2 + a_2^2 + \dots + a_n^2)(b_1^2 + b_2^2 + \dots + b_n^2),$$
dấu bằng xảy ra khi tồn tại $\lambda$ sao cho $a_i = \lambda b_i,\ \forall i = \overline{1, n}$.

Khi chứng minh bất đẳng thức này, người ta xét hàm số sau:
$$f(x) = (a_1 x + b_1)^2 + (a_2 x + b_2)^2 + \dots + (a_n x + b_n)^2.$$

Hãy phân tích rõ dựa trên cơ sở nào lại đề xuất được hàm số $f(x)$ có dạng như vậy. Đó là mấu chốt quyết định lời giải bài toán.

### Bài toán 3
Với $a, b, c$ là các số dương chứng minh bất đẳng thức:
$$\frac{a^3}{a^2 + ba + b^2} + \frac{b^3}{b^2 + bc + c^2} + \frac{c^3}{a^2 + ac + c^2} \ge \frac{a + b + c}{3}.$$

Khi chứng minh bất đẳng thức này, có lời giải đã xuất phát từ việc chứng minh bất đẳng thức:
$$\frac{a^3}{a^2 + ab + b^2} \ge \frac{2a - b}{3}. \tag{*}$$

Hãy phân tích: Trên cơ sở nào đề xuất được bất đẳng thức $(*)$ và có thể đề xuất được dạng tổng quát của $(*)$ để từ đó suy ra các bất đẳng thức khác.
