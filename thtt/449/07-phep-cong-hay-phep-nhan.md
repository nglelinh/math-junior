---
layout: thtt_article
title: "Phép cộng hay phép nhân"
slug: "07-phep-cong-hay-phep-nhan"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Đình Huy (GV THPT chuyên Nguyễn Quang Diêu, Đồng Tháp)"
issue: 449
month: "11"
year: 2014
magazine_pages: "14–15, tiếp tr. 27–28"
pages: "14–15, 27–28"
lang: vi
permalink: /thtt/449/07-phep-cong-hay-phep-nhan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

*Bài toán Tổ hợp ngày càng xuất hiện nhiều hơn trong các đề thi HSG Quốc gia cũng như Quốc tế. Nhằm giúp các em học sinh tiếp cận bài toán này một cách bài bản và chuyên sâu hơn, tôi xin giới thiệu đến các em một số vấn đề liên quan. Mở đầu là một kĩ năng gốc của bài toán đếm: cộng hay nhân?*

**Thí dụ 1.** *Xác định số lớn nhất thu được khi xóa đi 100 chữ số trong số sau:*
$$12345678910111213\dots99100,$$
*với số trên được tạo thành từ các số nguyên từ 1 đến 100 xếp theo thứ tự từ trái sang phải.*

**Lời giải.** Ta bắt đầu với một vài phép đếm. Có 9 số có 1 chữ số. Từ 10 đến 99, có $99 - 10 + 1 = 90$ số có hai chữ số. Do đó, con số trên có $9 + 2\cdot 90 + 3 = 192$ chữ số. Sau khi xóa đi 100 chữ số, ta có được số gồm 92 chữ số. Với bất cứ hai số có cùng số chữ số, số có chữ số đầu lớn hơn sẽ lớn hơn. Do đó, số chúng ta cần tìm phải bắt đầu bằng càng nhiều số 9 càng tốt. Vì vậy, đầu tiên ta xóa 8 chữ số ngoài cùng bên trái. Sau đó, ta xóa chuỗi $101112\dots 181$ gồm tổng cộng $9\times 2 + 1 = 19$ chữ số. Tương tự, ta xóa chuỗi $202122\dots 282$, $303132\dots 383$, $404142\dots 484$. Vậy ta đã xóa $8 + 19\times 4 = 84$ chữ số, hiện ta thu được số sau:
$$9999950515253\dots 99100 \tag{*}$$
Ta cần xóa 16 chữ số nữa. Nếu chỉ xóa chuỗi $505152\dots 57$ gồm 16 chữ số ta thu được số $9999958596061\dots 99100$.
Đừng quá nhanh, bạn ạ! Nếu để 5 chữ số 9 đứng đầu, giá trị lớn nhất có thể của chữ số tiếp theo là 7, thu được khi xóa chuỗi $505152\dots 565$ gồm 15 chữ số. Chữ số cuối cùng cần xóa là 5 trong 58. Do đó, câu trả lời là:
$$9999978596061\dots 99100. \quad \square$$

---

**Thí dụ 2.** *Giáo sư $A, B, C$ và $D$ đang cho sinh viên $E$ thi vấn đáp về toán tổ hợp. Bốn giáo sư đang ngồi thành hàng. Vì là đồng chủ tịch của ủy ban kỳ thi, giáo sư $A$ và $D$ phải ngồi cạnh nhau. Vì là cố vấn cho sinh viên $E$, giáo sư $C$ cần ngồi cạnh đồng chủ tịch của kỳ thi. Các giáo sư có thể ngồi theo bao nhiêu cách?*

**Lời giải.** Số vị trí mà giáo sư $C$ có thể ngồi sẽ thay đổi khi vị trí ngồi của giáo sư $A$ thay đổi. Mẹo của bài này không phải là xếp vị trí ngồi cụ thể cho một giáo sư bất kỳ trước tiên, mà xếp bốn giáo sư vào các vị trí có tương quan với nhau rồi mới xếp chỗ cho họ. Theo đề bài, giáo sư $A, D$ và $C$ có thể ngồi theo một trong các cách: $(A, D, C)$, $(C, A, D)$, $(D, A, C)$, $(C, D, A)$. Với mỗi cách xếp trên, giáo sư $B$ có thể ngồi ở ghế đầu hoặc cuối. Do đó, câu trả lời là $2 + 2 + 2 + 2 = 8$. $\square$

---

**Quy tắc cộng.** *Nếu sự kiện $A$ có thể xảy ra theo $a$ cách và sự kiện $B$ có thể xảy ra theo $b$ cách (không đồng thời) thì sự kiện hoặc $A$ hoặc $B$ có thể xảy ra theo $a + b$ cách. Diễn đạt bằng ngôn ngữ tập hợp: Cho $S$ là một tập hợp; nếu $A_1, A_2, \dots, A_n$ là một phân hoạch của $S$ thì $|S| = |A_1| + |A_2| + \dots + |A_n|$, trong đó $|X|$ là số lượng phần tử của tập hợp $X$.*

---

**Thí dụ 3.** *Xác định số lượng hình vuông vẽ được sao cho mọi đỉnh của hình vuông đều nằm trong mảng $10\times 10$ tạo thành từ các dãy điểm cách đều nhau như Hình 1.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-07-h1-grid10x10.svg' | relative_url }}" alt="Hình 1 — Lưới điểm 10x10">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Ta gọi 4 điểm bất kỳ là một bộ tứ $n\times n$ nếu chúng là các đỉnh của một hình vuông cạnh $n$ song song với mép của mảng, và hình vuông đó gọi là hình vuông bộ tứ. Có $9^2 = 81$ bộ tứ $1\times 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-07-h2-grid-2x2.svg' | relative_url }}" alt="Hình 2 — Đếm bộ tứ 2x2 trong mảng 10x10">
  <figcaption>Hình 2</figcaption>
</figure>

Dễ thấy có 8 bộ tứ $2\times 2$ trong mảng $3\times 10$ như Hình 2, và có 8 mảng $3\times 10$ như vậy trong mảng $10\times 10$. Do đó có $8^2$ bộ tứ $2\times 2$. Tương tự có $7^2$ bộ tứ $3\times 3$, và tổng quát với $1 \le k \le 9$ có $(10 - k)^2$ bộ tứ $k\times k$.

Điểm khó của bài là có những hình vuông có cạnh không song song với mép mảng. Tuy nhiên, mỗi hình vuông như vậy đều nội tiếp duy nhất một hình vuông bộ tứ (Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-07-h3-inscribed-sq.svg' | relative_url }}" alt="Hình 3 — Hình vuông nội tiếp hình vuông bộ tứ">
  <figcaption>Hình 3</figcaption>
</figure>

Trong một hình vuông bộ tứ $k\times k$, có đúng $k$ hình vuông nội tiếp (bao gồm chính hình vuông bộ tứ đó). Ví dụ, với $k = 4$ ta có Hình 4.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-07-h4-4x4-inscribed.svg' | relative_url }}" alt="Hình 4 — 4 hình vuông nội tiếp trong bộ tứ 4x4">
  <figcaption>Hình 4</figcaption>
</figure>

Tổng hợp lại, đáp án bài toán là:
$$\sum_{k=1}^9 (10 - k)^2 \cdot k = \sum_{k=1}^9 (100k - 20k^2 + k^3) = 100\cdot\frac{9\cdot 10}{2} - 20\cdot\frac{9\cdot 10\cdot 19}{6} + \left(\frac{9\cdot 10}{2}\right)^2 = 4500 - 5700 + 2025 = 825.$$

---

**Thí dụ 4.** *(Tài liệu Toán PEA, Richard Parris) Để có thể mở tủ đựng đồ tại phòng tập thể hình, An phải nhớ mã số gồm 3 số. Hai trong số đó là 17 và 24, nhưng anh lại quên mất số thứ ba và không biết thứ tự của các số này. Số thứ ba nhận một trong các giá trị từ 1 đến 40. Nếu mỗi lần thử nhập mất 10 giây thì nhiều nhất mất bao lâu để An thử hết tất cả các khả năng?*

**Lời giải.** Xét 6 tập hợp con:
$$\begin{aligned}
A_1 &= \{(x, 17, 24) \mid 1 \le x \le 40\}, & A_2 &= \{(x, 24, 17) \mid 1 \le x \le 40\}, \\
A_3 &= \{(17, x, 24) \mid 1 \le x \le 40\}, & A_4 &= \{(24, x, 17) \mid 1 \le x \le 40\}, \\
A_5 &= \{(17, 24, x) \mid 1 \le x \le 40\}, & A_6 &= \{(24, 17, x) \mid 1 \le x \le 40\}.
\end{aligned}$$
Mỗi tập có 40 phần tử. Nếu vội vàng áp dụng quy tắc cộng ra $40\cdot 6 = 240$ dãy (40 phút) là sai, vì các tập $A_i$ không rời nhau từng đôi một. Thực tế, 6 dãy số $(17, 17, 24)$, $(17, 24, 17)$, $(24, 17, 17)$, $(17, 24, 24)$, $(24, 17, 24)$, $(24, 24, 17)$ mỗi dãy thuộc đúng hai tập hợp nên bị đếm hai lần. Do đó chỉ có $240 - 6 = 234$ dãy cần thử, và thời gian nhiều nhất là $39$ phút. $\square$

Phép cộng và phép nhân liên quan mật thiết với nhau: phép nhân là cách viết ngắn gọn của phép cộng lặp nhiều lần. Ở Thí dụ 4, các dãy bị đếm nhiều lần có dạng $\{a, a, b\}$ với $\{a, b\} = \{17, 24\}$: có 2 cách chọn $(a, b)$ là $(17, 24)$ và $(24, 17)$, mỗi cặp có 3 hoán vị $(a, a, b)$, $(a, b, a)$, $(b, a, a)$, nên có đúng $2\cdot 3 = 6$ dãy bị đếm 2 lần.

Ta cũng có thể giải Thí dụ 2 bằng phép nhân: sắp xếp tương đối $A$ và $D$ có 2 cách: $(A, D)$ và $(D, A)$; giáo sư $C$ có 2 cách ngồi cạnh (bên phải hoặc bên trái); giáo sư $B$ có 2 cách ngồi (bên phải hoặc bên trái). Đáp án là $2\cdot 2\cdot 2 = 8$.

---

**Quy tắc nhân.** *Nếu sự kiện $A_1$ có $a_1$ cách, $A_2$ có $a_2$ cách, ..., $A_n$ có $a_n$ cách thì tổng số cách để $A_1, A_2, \dots, A_n$ xảy ra liên tiếp là $a_1 a_2 \dots a_n$. Trong ngôn ngữ tập hợp: nếu $S = \{(s_1, s_2, \dots, s_n) \mid s_i \in S_i, 1 \le i \le n\}$ thì $|S| = |S_1|\cdot|S_2|\cdots|S_n|$.*

---

**Thí dụ 5.** *Một biển số xe có 3 ký tự đầu là dãy gồm 3 chữ cái trong bảng chữ cái (26 chữ cái) và 3 ký tự sau là dãy gồm 3 con số. Có thể làm ra bao nhiêu biển số xe khác nhau nếu không được dùng số 0 và chữ O trong cùng một biển số?*

**Lời giải.** Gọi $S_1$ là tập hợp các biển số không có số 0 và $S_2$ là tập hợp các biển số không có chữ O. Khi đó $|S_1| = 26^3 \cdot 9^3$ và $|S_2| = 25^3 \cdot 10^3$.
Nếu cộng lại $|S_1| + |S_2| = 26^3\cdot 9^3 + 25^3\cdot 10^3 > 26^3\cdot 10^3 = |S|$ (tổng số mọi biển số) thì rõ ràng bị dư do trùng lặp phần giao $S_3 = S_1 \cap S_2$ (các biển số không có cả số 0 lẫn chữ O), với $|S_3| = 25^3 \cdot 9^3$.
Theo **Quy tắc Bao hàm – Loại trừ**, số biển số thỏa mãn là:
$$|S_1| + |S_2| - |S_3| = 26^3 \cdot 9^3 + 25^3 \cdot 10^3 - 25^3 \cdot 9^3 = 17\,047\,279.$$

---

**Thí dụ 6.** *[AIME 1996] Trong một giải đấu có 5 đội tham gia, mỗi đội đấu một trận với từng đội còn lại. Mỗi đội có 50% cơ hội chiến thắng bất kỳ trận nào mà nó tham gia (không có trận hòa). Tính xác suất giải đấu không có hoặc một đội không thua trận nào hoặc một đội không thắng trận nào.*

**Lời giải.** Có tổng cộng $\dfrac{5\cdot 4}{2} = 10$ trận đấu, nên có $2^{10}$ kết quả đồng khả năng.
- Có 5 cách chọn một đội không thua trận nào (thắng cả 4 trận), 6 trận còn lại có $2^6$ kết quả, nên có $5\cdot 2^6$ giải đấu có một đội toàn thắng.
- Tương tự có $5\cdot 2^6$ giải đấu có một đội toàn thua.
- Số giải đấu có đồng thời một đội toàn thắng ($A$) và một đội toàn thua ($B$): có $A_5^2 = 20$ cách chọn cặp $(A, B)$; kết quả của 7 trận liên quan đến $A$ hoặc $B$ đã xác định, 3 trận còn lại có $2^3$ kết quả, nên có $20\cdot 2^3 = 5\cdot 2^5$ giải đấu như vậy.

Theo quy tắc Bao hàm – Loại trừ, số giải đấu thỏa mãn là:
$$2^{10} - 2\cdot 5\cdot 2^6 + 5\cdot 2^5 = 2^5(2^5 - 5\cdot 2^2 + 5) = 2^5 \cdot 17.$$
Xác suất cần tìm là $\dfrac{17\cdot 2^5}{2^{10}} = \dfrac{17}{32}$.

---

**Thí dụ 7.** *Hoa có các hộp sơn gồm 8 màu khác nhau. Cô muốn sơn một bộ bốn hình vuông của một tấm bảng $2\times 2$ sao cho các hình vuông cạnh nhau được sơn màu khác nhau. Tìm số phương án sơn màu khác nhau mà Hoa có thể tạo ra. Hai phương án sơn màu được xem là giống nhau nếu có thể thu được phương án này bằng cách xoay phương án kia.*

**Lời giải.** Hoa cần ít nhất 2 và nhiều nhất 4 màu. Có 3 trường hợp như Hình 5.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-07-h5-to-mau-cases.svg' | relative_url }}" alt="Hình 5 — Ba trường hợp tô màu bảng 2x2">
  <figcaption>Hình 5</figcaption>
</figure>

- **Trường hợp (i):** Có $A_8^4$ cách chọn 4 màu khác nhau $A, B, C, D$. Mỗi cách sơn có thể xoay $90^\circ$ ngược chiều kim đồng hồ 3 lần tạo thành 4 vị trí trùng nhau (Hình 6), nên có $\dfrac{A_8^4}{4} = 420$ cách sơn màu khác nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-07-h6-case1-rotations.svg' | relative_url }}" alt="Hình 6 — 4 phép xoay ở trường hợp (i)">
  <figcaption>Hình 6</figcaption>
</figure>

- **Trường hợp (ii):** Có $A_8^3$ cách chọn 3 màu có thứ tự $A, B, C$. Nếu chia cho 4 sẽ ra $\dfrac{A_8^3}{4} = 84$, nhưng hãy thử kiểm tra với 7 màu: $\dfrac{A_7^3}{4} = \dfrac{105}{2}$ không nguyên — chứng tỏ phép chia 4 là sai! Thật vậy, khi chọn màu có thứ tự ($A_8^3$), ở Hình 7 cách sơn thứ nhất và thứ ba trùng nhau (chỉ đổi vai trò $B$ và $C$), tương tự cách thứ hai và thứ tư trùng nhau. Do đó mỗi cấu hình chỉ bị đếm 2 lần, nên số cách sơn thực tế là $\dfrac{A_8^3}{2} = 168$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-07-h7-case2-rotations.svg' | relative_url }}" alt="Hình 7 — Các phép xoay ở trường hợp (ii)">
  <figcaption>Hình 7</figcaption>
</figure>

- **Trường hợp (iii):** Có $A_8^2$ cách chọn 2 màu $A, B$. Mỗi cách xoay $90^\circ$ bị đếm 2 lần (Hình 8), nên có $\dfrac{A_8^2}{2} = 28$ cách.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/449/figures/fig-07-h8-case3-rotations.svg' | relative_url }}" alt="Hình 8 — 2 phép xoay ở trường hợp (iii)">
  <figcaption>Hình 8</figcaption>
</figure>

Vậy đáp án chính xác cho Thí dụ 7 là $420 + 168 + 28 = 616$.

## BÀI TẬP

1. Tìm số lượng số nguyên dương có 2 chữ số chia hết cho cả hai chữ số của nó.
2. *[AIME 2000]* Có 2 hộp, mỗi hộp chứa cả bi đen và trắng, và tổng số bi trong hai hộp là 25. Lấy ngẫu nhiên một bi từ mỗi hộp. Xác suất để cả hai bi đều là bi đen là $\dfrac{27}{50}$. Xác suất để cả hai bi đều là bi trắng là bao nhiêu?
3. Có 10 nữ và 4 nam trong lớp tổ hợp của thầy Dũng. Có bao nhiêu cách để xếp những học sinh này ngồi quanh một bàn tròn sao cho không có học sinh nam nào ngồi cạnh nhau?
4. Cho $n$ là một số nguyên lớn hơn 4, và cho $P_1P_2\dots P_n$ là đa giác lồi $n$ cạnh. Bình muốn vẽ $n - 3$ đường chéo phân vùng không gian bên trong đa giác thành $n - 2$ tam giác và các đường chéo chỉ giao nhau tại đỉnh của đa giác. Ngoài ra, anh muốn mỗi tam giác có ít nhất 1 cạnh chung với đa giác. Bình có thể chia như vậy theo bao nhiêu cách?
