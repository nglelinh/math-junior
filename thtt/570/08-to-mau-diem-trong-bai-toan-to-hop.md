---
layout: thtt_article
title: "Tô màu điểm trong bài toán tổ hợp"
slug: "to-mau-diem-trong-bai-toan-to-hop"
section: "Phương pháp giải toán"
author: "Cao Nguyễn Minh Hiền – Cao Minh Quang (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 570
month: 12
year: 2024
magazine_pages: "32–42"
pages: "32–42"
lang: vi
permalink: /thtt/570/to-mau-diem-trong-bai-toan-to-hop/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Tô màu và phủ hình là một mảng quan trọng của toán tổ hợp. Ngoài những dạng toán phủ hình chúng ta còn gặp nhiều bài toán về tô màu một số số, một số điểm nào đó của tập hợp. Đa số các bài toán này không có cách giải tổng quát, nên học sinh rất khó khăn khi tiếp cận và trình bày lời giải. Trong bài viết này, chúng tôi tổng hợp, hệ thống, phân tích cách tiếp cận và khai thác giả thiết chuỗi bài toán có nội dung *"Tô màu điểm"* nhằm phục vụ cho công tác bồi dưỡng học sinh giỏi đạt hiệu quả cao nhất.

Việc giải quyết bài toán "Tô màu điểm" cần sử dụng một số phương pháp quen thuộc của toán hình học tổ hợp: nguyên lý quy nạp, nguyên lý Dirichlet, nguyên lý cực hạn, nguyên lý bất biến, phương pháp đếm bằng hai cách, phương pháp phản chứng, ...

---

### Các mô hình và bài toán tiêu biểu

**Bài toán 1.** *Cho $50$ điểm trên mặt phẳng mà không có ba điểm nào thẳng hàng. Mỗi điểm trong số các điểm này được tô bởi một trong bốn màu: xanh, đỏ, tím, vàng. Chứng minh có một màu được tô cho cả ba đỉnh của ít nhất $130$ tam giác không cân.*

**Phân tích.** Ở đây có $50$ điểm được tô bởi $4$ màu khác nhau, và yêu cầu là xác định số tam giác có ba đỉnh cùng màu. Dùng nguyên lý Dirichlet cố định số điểm cùng màu, đếm số tam giác và số tam giác cân, rồi dùng nguyên lý bù trừ suy ra số tam giác không cân.

**Lời giải.** Do $50 = 4 \cdot 12 + 2$ nên theo nguyên lý Dirichlet có ít nhất $13$ điểm được tô cùng một màu. Các điểm này tạo nên $C_{13}^2 = 78$ đoạn thẳng và $C_{13}^3 = 286$ tam giác. Rõ ràng với mỗi đoạn thẳng $AB$, ta có tối đa $2$ tam giác cân có đáy là $AB$ (vì nếu có $3$ tam giác cân $ABC, ABD, ABE$ thì $C, D, E$ cùng nằm trên trung trực $AB$, tức thẳng hàng, mâu thuẫn). Do đó, có tối đa $78 \cdot 2 = 156$ tam giác cân và tương ứng có ít nhất $286 - 156 = 130$ tam giác không cân.

---

**Bài toán 2.** *Mỗi điểm trong số $2009$ điểm cho trước trên mặt phẳng được tô bởi một trong hai màu: xanh hoặc đỏ. Biết rằng mỗi đường tròn đơn vị có tâm màu xanh đi qua đúng hai điểm đỏ. Hỏi có nhiều nhất bao nhiêu điểm xanh?*

**Lời giải.** Rõ ràng mỗi cặp điểm đỏ thuộc tối đa hai đường tròn đơn vị có tâm màu xanh. Gọi $n$ là số điểm đỏ thì số cặp tương ứng là $\dfrac{n(n - 1)}{2}$ và sẽ không có quá $n(n - 1)$ đường tròn có tâm xanh. Suy ra tổng số điểm không vượt quá $n(n - 1) + n = n^2$ điểm. Do đó $n^2 \ge 2009 \Rightarrow n \ge 45$, suy ra số điểm xanh không vượt quá $2009 - 45 = 1964$.

*Xây dựng mô hình:* Xếp $45$ điểm đỏ phân biệt lên một đoạn thẳng có độ dài bằng $1$, vẽ $45$ đường tròn đơn vị có tâm đỏ. Chúng đôi một cắt nhau tại $2C_{45}^2 = 1980$ giao điểm phân biệt. Tô màu xanh đúng $1964$ giao điểm trong số đó thì mỗi đường tròn đơn vị tâm xanh đi qua đúng hai điểm đỏ. Vậy số điểm xanh lớn nhất là $1964$.

---

**Bài toán 3.** *Mỗi số từ $1$ đến $25$ được tô xanh hoặc đỏ. Tìm các cách tô màu thỏa mãn đồng thời các điều kiện sau:*
- *i) Số $5$ tô màu đỏ.*
- *ii) Nếu hai số $x, y$ khác màu và $x + y \le 25$ thì số $x + y$ được tô màu xanh.*
- *iii) Nếu hai số $x, y$ khác màu và $xy \le 25$ thì số $xy$ được tô màu đỏ.*

**Lời giải.**
- **TH1:** Số $1$ được tô màu đỏ. Giả sử tồn tại $k \in \{2, 3, \ldots, 25\}$ được tô màu xanh thì $1$ và $k$ khác màu và $1 \cdot k \le 25$ nên $k$ được tô màu đỏ, vô lý. Vậy tất cả các số từ $1$ đến $25$ được tô màu đỏ.
- **TH2:** Số $1$ được tô màu xanh. Theo i) số $5$ đỏ và do $5 = 4 + 1$ nên $4$ xanh. Vì $5 = 2 + 3$ đỏ nên $2$ và $3$ cùng màu; nếu cùng đỏ thì $3 = 2 + 1$ xanh (vô lý), nên $2, 3$ đều xanh. Các số còn lại được xác định theo bảng:
  - $6 = 5 + 1,\ 7 = 5 + 2,\ 8 = 5 + 3,\ 9 = 5 + 4$: **Xanh**.
  - $10 = 5 \cdot 2$: **Đỏ**.
  - $11 = 5 + 6,\ 12 = 5 + 7,\ 13 = 5 + 8,\ 14 = 5 + 9$: **Xanh**.
  - $15 = 5 \cdot 3$: **Đỏ**.
  - $16 = 15 + 1,\ 17 = 15 + 2,\ 18 = 15 + 3,\ 19 = 15 + 4$: **Xanh**.
  - $20 = 2 \cdot 10$: **Đỏ**.
  - $21 = 20 + 1,\ 22 = 20 + 2,\ 23 = 20 + 3,\ 24 = 20 + 4$: **Xanh**.
  - $25$: có thể tô **Xanh** ($25 = 1 \cdot 25$ không mâu thuẫn) hoặc **Đỏ** ($25 = 10 + 15$).

Tóm lại có $3$ cách tô màu:
1. Tất cả $25$ số cùng màu đỏ.
2. Tô xanh các số không chia hết cho $5$ và số $25$; tô đỏ các số $5, 10, 15, 20$.
3. Tô xanh các số không chia hết cho $5$; tô đỏ các số $5, 10, 15, 20, 25$.

*(Bài toán 3.1 tương tự cho các số từ $1$ đến $15$ với số $15$ tô màu đỏ.)*

---

**Bài toán 4.** *Cho $n$ là một số nguyên dương chẵn, $n \ge 4$. Ta tô màu mỗi số từ $1$ đến $n$ sao cho $\dfrac{n}{2}$ số được tô màu xanh và $\dfrac{n}{2}$ số còn lại được tô màu đỏ. Kí hiệu $f_n$ là số các số nguyên dương bất kì mà nó có thể viết được dưới dạng tổng hai số khác màu.*
a) *Tìm tất cả các giá trị của $f_4$.*
b) *Khi $n \ge 8$, chứng minh rằng $f_n < 2n - 3$. Hãy chỉ ra một cách tô màu thỏa mãn $f_n = 2n - 5$.*

**Lời giải.**
a) Không mất tính tổng quát giả sử $1$ tô màu xanh (X):
- 1X, 2X, 3Đ, 4Đ $\Rightarrow$ các tổng khác màu là $4, 5, 6 \Rightarrow f_4 = 3$.
- 1X, 2Đ, 3X, 4Đ $\Rightarrow$ các tổng khác màu là $3, 5, 7 \Rightarrow f_4 = 3$.
- 1X, 2Đ, 3Đ, 4X $\Rightarrow$ các tổng khác màu là $3, 4, 6, 7 \Rightarrow f_4 = 4$.
Vậy $f_4 \in \{3; 4\}$.

b) Các tổng hai số khác màu nằm từ $1 + 2 = 3$ đến $(n - 1) + n = 2n - 1$, nên $f_n \le 2n - 3$. Nếu $f_n = 2n - 3$ thì mọi số từ $3$ đến $n - 1$ đều là tổng hai số khác màu; coi $1$X, $2$Đ thì lần lượt suy ra $3$Đ, $4$Đ, ..., $(n - 2)$Đ, có ít nhất $n - 3 > \dfrac{n}{2}$ số đỏ (vì $n \ge 8$), vô lý. Do đó $f_n < 2n - 3$.
Với $n = 2k$, tô X các số $1, 2, 4, 6, \ldots, 2k - 2$ và tô Đ các số $3, 5, 7, \ldots, 2k - 1, 2k$ thì tập tổng hai số khác màu là $\{4, 5, 6, 7, \ldots, 4k - 2\}$, gồm đúng $4k - 5 = 2n - 5$ số.

---

**Bài toán 5** *(từ IMO Shortlist 2016).* *Cho đa giác đều $(H)$ có $2017$ đỉnh mà mỗi đỉnh được tô bởi một trong ba màu: xanh, đỏ, vàng với số lượng lần lượt là $a, b, c$ đều lẻ. Gọi $x, y, z$ lần lượt là số tam giác cân có ba đỉnh thuộc $(H)$ mà các đỉnh của mỗi tam giác được tô bởi: một màu, hai màu, ba màu.*
a) *Chứng minh rằng $3x + y = 3(C_a^2 + C_b^2 + C_c^2)$.*
b) *Chứng minh rằng $z > 0$.*

**Lời giải.**
a) Vì $2017$ lẻ và $(2017, 3) = 1$, không có tam giác đều nào và với mỗi cặp hai đỉnh $A, B$ bất kỳ luôn có đúng $3$ cách chọn đỉnh thứ ba để tạo thành tam giác cân. Đếm số bộ $(M, N, P)$ gồm hai đỉnh $M, N$ cùng màu (không tính thứ tự) và đỉnh $P$ tạo thành tam giác cân tại $P$ (hoặc cân chứa $M, N$):
- Đếm theo màu: $3(C_a^2 + C_b^2 + C_c^2)$.
- Đếm theo loại tam giác: tam giác loại $x, y, z$ đóng góp lần lượt $3, 1, 0$ cặp cùng màu, nên có $3x + y$ bộ.
Suy ra $3x + y = 3(C_a^2 + C_b^2 + C_c^2)$.

b) Giả sử $z = 0$, khi đó $x + y = C_{2017}^2$. Từ câu a) ta có:
$$3(x + y) - 2y = \frac{3}{2}(a^2 + b^2 + c^2 - 2017) \Rightarrow 3 \cdot 2017^2 - 4y = 3(a^2 + b^2 + c^2)$$
$$\Rightarrow 3 \cdot 2017^2 \equiv 3(a^2 + b^2 + c^2) \pmod{4}.$$
Tuy nhiên $a, b, c$ đều lẻ nên $3(a^2 + b^2 + c^2) \equiv 3 \cdot 3 \equiv 1 \pmod{4}$, còn $3 \cdot 2017^2 \equiv 3 \pmod{4}$, mâu thuẫn. Vậy $z > 0$.

---

**Bài toán 6.** *Trên mặt phẳng, cho một số điểm màu đỏ và một số điểm màu xanh. Người ta nối các điểm khác màu lại với nhau sao cho mỗi điểm xanh được nối với một hoặc hai điểm đỏ, ngược lại mỗi điểm đỏ được nối với ít nhất một điểm xanh. Chứng minh rằng ta có thể xóa đi không quá một nửa số điểm sao cho với các điểm còn lại, mỗi điểm màu xanh được nối với đúng một điểm màu đỏ.*

**Lời giải.** Gọi $m, n$ là số điểm xanh và số điểm đỏ; giả sử có $x$ điểm xanh loại 1 (nối với 1 điểm đỏ) và $y$ điểm xanh loại 2 (nối với 2 điểm đỏ), $x + y = m$. Đặt $k = \left\lfloor \dfrac{n}{2} \right\rfloor$. Một phương án xóa điểm gọi là *tốt* nếu xóa đúng $k$ điểm đỏ tùy ý, đồng thời xóa tất cả các điểm xanh loại 1 nối với một trong $k$ điểm đỏ đó và tất cả các điểm xanh loại 2 không nối với điểm đỏ nào trong $k$ điểm đỏ đó. Có tất cả $C_n^k$ phương án tốt. Tổng số điểm xanh bị xóa qua mọi phương án tốt là:
$$S = x C_{n-1}^{k-1} + y\left(C_{n-2}^{k-2} + C_{n-2}^k\right).$$
Do $C_{n-1}^{k-1} \le \dfrac{1}{2}C_n^k$ và $C_{n-2}^{k-2} + C_{n-2}^k \le \dfrac{1}{2}C_n^k$, theo nguyên lý Dirichlet tồn tại một phương án tốt có số điểm xanh bị xóa $t \le \dfrac{S}{C_n^k} \le \dfrac{x + y}{2} = \dfrac{m}{2}$. Kết hợp $k = \left\lfloor \dfrac{n}{2} \right\rfloor$ ta được $t + k \le \dfrac{m + n}{2}$ (đpcm).

---

**Bài toán 7.** *Xét số nguyên dương $n > 1$, người ta muốn tô tất cả các số tự nhiên bởi một trong hai màu: xanh hoặc đỏ sao cho: i) Mỗi số tô một màu, mỗi màu tô vô số số; ii) Tổng của $n$ số đôi một khác nhau được tô cùng màu là một số cùng màu. Có thể thực hiện phép tô màu nói trên hay không, nếu a) $n = 2012$? b) $n = 2013$?*

**Lời giải.**
a) Giả sử tô được với $n = 2012$. Vì mỗi màu có vô số số, tồn tại $a_1$ xanh và $b_1 = a_1 + 1$ đỏ; $b_2$ đỏ và $a_2 = b_2 + 1$ xanh; ...; $b_{2012}$ đỏ và $a_{2012} = b_{2012} + 1$ xanh (đôi một khác nhau). Khi đó $N = \sum_{i=1}^{2012} a_i$ màu xanh và $M = \sum_{i=1}^{2012} b_i$ màu đỏ, nhưng $N = M$, mâu thuẫn. Vậy không thể thực hiện khi $n = 2012$.
b) Với $n = 2013$, tô các số chẵn màu xanh và các số lẻ màu đỏ: tổng $2013$ số chẵn là chẵn (xanh), tổng $2013$ số lẻ là lẻ (đỏ). Vậy có thể thực hiện được.

---

**Bài toán 8.** *Tập hợp các số nguyên dương được tô bởi hai màu: đen hoặc trắng. Giả sử tổng của hai số khác màu luôn được tô đen và có vô hạn số tô màu trắng. Gọi $a$ là một số nguyên dương được tô trắng, hỏi số $a^{2015} - a$ được tô màu gì?*

**Lời giải.** Gọi $p$ là số nguyên dương bé nhất tô màu trắng. Ta chứng minh một số nguyên dương tô màu trắng khi và chỉ khi nó là bội của $p$:
- Nếu tồn tại $k$ màu trắng không chia hết cho $p$, viết $k = lp + r\ (0 < r < p)$. Từ $k = p + (k - p)$ với $k, p$ trắng suy ra $k - p$ trắng; tiếp tục suy ra $r$ trắng, mâu thuẫn tính nhỏ nhất của $p$.
- Nếu tồn tại $m = pq$ màu đen thì $m + p = p(q + 1)$ đen, suy ra mọi bội của $p$ lớn hơn $m$ đều đen, mâu thuẫn với giả thiết có vô hạn số trắng.

Vì $a$ trắng nên $a \mathrel{\vdots} p \Rightarrow (a^{2015} - a) \mathrel{\vdots} p$, do đó $a^{2015} - a$ được tô **màu trắng**.

---

**Bài toán 9.** *Tìm số nguyên dương $n$ bé nhất ($n > 2$) thỏa mãn: mọi cách tô hai màu cho $n$ điểm cách đều nhau $A_1, A_2, \ldots, A_n$ trên một đường thẳng luôn tồn tại ba điểm $A_i, A_j, A_{2j-i}$ cùng màu.*

**Lời giải.** Phát biểu tương đương: tìm $n$ nhỏ nhất để mọi cách tô 2 màu tập $\{1, 2, \ldots, n\}$ luôn có 3 số cùng màu lập thành cấp số cộng.
- Với $n \le 8$: tô $1, 2, 5, 6$ xanh và $3, 4, 7, 8$ đỏ — không có bộ ba cùng màu nào lập thành cấp số cộng.
- Với $n = 9$: giả sử có cách tô không chứa cấp số cộng cùng màu, không mất tổng quát giả sử $5$ xanh.
  - Nếu $4, 6$ cùng đỏ $\Rightarrow 2, 8$ xanh $\Rightarrow (2, 5, 8)$ cùng xanh (vô lý).
  - Nếu $4, 6$ khác màu, giả sử $4$ xanh và $6$ đỏ $\Rightarrow 3$ đỏ $\Rightarrow 9$ xanh $\Rightarrow 1$ đỏ, $7$ đỏ $\Rightarrow 8$ xanh $\Rightarrow 2$ đỏ $\Rightarrow (1, 2, 3)$ cùng đỏ (vô lý).
Vậy $n = 9$.

---

**Bài toán 10.** *Tìm số nguyên dương $k$ bé nhất sao cho có thể tô màu các số nguyên dương từ $1$ đến $2011$ bằng $k$ màu khác nhau để không có hai số nào cùng màu là bội của nhau.*

**Lời giải.** Các số $2^0, 2^1, 2^2, \ldots, 2^{10}$ đôi một là bội của nhau nên phải tô bởi $11$ màu khác nhau, suy ra $k \ge 11$. Với $k = 11$, phân hoạch $\{1, \ldots, 2011\}$ thành $11$ tập $A_i = \{2^i, 2^i + 1, \ldots, 2^{i+1} - 1\}$ ($i = 0, \ldots, 9$) và $A_{10} = \{2^{10}, \ldots, 2011\}$, tô tập $A_i$ bằng màu thứ $i + 1$. Trong mỗi tập không có hai số nào là bội của nhau. Vậy $k_{\min} = 11$.

---

### Bài tập dành cho bạn đọc (có hướng dẫn và gợi ý giải)

**Bài toán 1.** *Người ta tô màu tất cả các số nguyên dương bằng hai màu trắng và đen. Biết tổng hai số khác màu là số tô đen và có vô hạn số tô trắng. Gọi $q$ là số nguyên dương nhỏ nhất lớn hơn $1$ được tô đen. Chứng minh $q$ là số nguyên tố.*

*Lời giải.* Nếu $1$ trắng thì từ $q$ đen suy ra $q + 1, q + 2, \ldots$ đều đen (vô lý). Vậy $1$ đen. Nếu $q > 3$ thì $1 < q - 2 < q \Rightarrow q - 2$ trắng $\Rightarrow (q - 2) + 1 = q - 1$ đen (mâu thuẫn tính nhỏ nhất của $q$). Vậy $q = 2$ hoặc $q = 3$, đều là số nguyên tố.

**Bài toán 2 [Ả Rập, 2015].** *Mười đỉnh của đa giác đều $20$ cạnh $A_1 A_2 \ldots A_{20}$ được tô đen và các đỉnh còn lại tô trắng. Xét tập $S$ gồm đường chéo $A_1 A_4$ và tất cả các đường chéo cùng độ dài. Chứng minh số đường chéo hai đầu cùng đen bằng số đường chéo hai đầu cùng trắng, và tìm tất cả giá trị có thể của số đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-08-1.svg' | relative_url }}" alt="Đa giác đều 20 cạnh và tập đường chéo bước 3">
</figure>

*Lời giải.* Vì $\gcd(20, 3) = 1$, các đường chéo thuộc $S$ tạo thành một chu trình đi qua tất cả $20$ đỉnh. Chia chu trình thành $k$ nhóm đỉnh đen liên tiếp và $k$ nhóm đỉnh trắng liên tiếp. Trong mỗi nhóm kích thước $a$ có $a - 1$ đường chéo cùng màu, nên tổng số đường chéo hai đầu trắng bằng tổng số đường chéo hai đầu đen và cùng bằng $10 - k$. Do $1 \le k \le 10$ (hoặc $0$ nếu xét tách; trên báo nêu các giá trị $1, 2, 3, \ldots, 10$, thực tế $0 \le 10 - k \le 9$).

**Bài toán 3 [Việt Nam, 2014].** *Cho đa giác đều $103$ cạnh. Tô màu đỏ $79$ đỉnh và màu xanh $24$ đỉnh còn lại. Gọi $A$ là số cặp đỉnh đỏ kề nhau, $B$ là số cặp đỉnh xanh kề nhau. a) Tìm tất cả cặp $(A, B)$ có thể. b) Xác định số cách tô để $B = 14$ (hai cách quay trùng nhau xem là một).*

*Lời giải.* a) Gọi $k$ là số dãy đỉnh xanh liên tiếp (cũng bằng số dãy đỏ liên tiếp). Ta có $A = 79 - k,\ B = 24 - k$ với $1 \le k \le 24$ (hoặc $0 \le k \le 24$ theo bài in).
b) $B = 14 \Rightarrow k = 10$. Số nghiệm nguyên dương của $\sum_{i=1}^{10} a_i = 24$ và $\sum_{i=1}^{10} b_i = 79$ lần lượt là $C_{23}^9$ và $C_{78}^9$. Do chia cho $10$ phép quay tương ứng nhóm, số cách tô là $\dfrac{1}{10} C_{23}^9 C_{78}^9$.

**Bài toán 4.** *Giả sử $S$ là tập hữu hạn điểm tô xanh hoặc đỏ. Gọi $A_1, \ldots, A_{68}$ là các tập con $5$ phần tử của $S$ sao cho mỗi $A_i$ chứa ít nhất một điểm đỏ và mọi bộ ba điểm bất kỳ của $S$ thuộc đúng một $A_i$. a) Tìm $\lvert S \rvert$. b) Có tồn tại $A_i$ chứa đúng $4$ hoặc $5$ điểm đỏ không?*

*Lời giải.* a) Đếm bộ ba bằng hai cách: $C_n^3 = 68 C_5^3 = 680 \Leftrightarrow n = 17$.
b) Giả sử mọi $A_i$ có tối đa $3$ điểm đỏ. Gọi $r$ là số điểm đỏ của $S$, đếm số bộ ba gồm $1$ đỏ $2$ xanh bằng hai cách ta được $C_r^1 C_{17-r}^2 = 3 C_r^3 + 6(68 - C_r^3) \Leftrightarrow r^3 - 18r^2 + 137r = 408$, phương trình vô nghiệm nguyên. Vậy luôn tồn tại $A_i$ chứa $4$ hoặc $5$ điểm đỏ.

**Bài toán 5.** *Cho đa giác $2016$ đỉnh cùng tô xanh. Mỗi thao tác đổi màu $k$ đỉnh liên tiếp. Hỏi có đổi được hết sang đỏ với $k = 4,\ k = 5$ hoặc $k = 64$?*

*Lời giải.* Với $k = 4$: Có ($2016 \mathrel{\vdots} 4$, chia thành các cụm rời nhau 4 đỉnh). Với $k = 5$: Có (đổi màu tất cả $2016$ cụm $5$ đỉnh liên tiếp, mỗi đỉnh đổi màu $5$ lần). Với $k = 64$: Không ($\gcd(64, 2016) = 32$, chia thành $32$ nhóm đồng dư mod $32$, mỗi nhóm $63$ đỉnh lẻ; mỗi bước đổi màu đúng $2$ đỉnh trong mỗi nhóm nên số đỉnh đỏ trong mỗi nhóm luôn chẵn, không thể đạt $63$).

**Bài toán 6.** *Trên bảng có $n$ điểm (không 3 điểm thẳng hàng) nối với nhau từng đôi một; mỗi đoạn tô bởi một trong $n$ màu sao cho với mọi bộ ba màu tùy ý, tồn tại tam giác có 3 cạnh tô đúng 3 màu đó. Hỏi $n$ có thể bằng a) $6$? b) $7$?*

*Lời giải.* a) Không: mỗi màu phải xuất hiện ít nhất $3$ cạnh (vì có $C_5^2 = 10$ cặp màu khác cần ghép, trong khi mỗi cạnh chỉ thuộc $4$ tam giác nên $2$ cạnh chỉ tạo tối đa $8 < 10$ tam giác), suy ra tổng số cạnh $\ge 6 \cdot 3 = 18 > C_6^2 = 15$, vô lý.
b) Có: đặt $7$ đỉnh thành thất giác đều $ABCDEFG$, tô mỗi lớp $3$ cạnh/đường chéo song song bằng cùng một màu (màu 1: $AB, CG, DF$; màu 2: $BC, AD, GE$; ...; màu 7: $AG, BF, CE$). Kiểm tra trực tiếp mọi bộ ba màu chứa màu 1 đều xuất hiện tam giác tương ứng; do đối xứng suy ra thỏa mãn cho mọi bộ ba màu.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-08-2.svg' | relative_url }}" alt="Mô hình tô 7 màu đồ thị đầy đủ K7 theo 7 lớp song song">
</figure>

**Bài toán 7 [China 2016].** *Chứng minh với mỗi $n \in \mathbb{N}^*$, có thể tô tất cả các điểm hữu tỉ trên mặt phẳng bằng $n$ màu $1, \ldots, n$ sao cho mọi đoạn thẳng nối hai điểm hữu tỉ đều chứa điểm hữu tỉ của cả $n$ màu.*
*Gợi ý.* Tô điểm hữu tỉ $(x; y) \ne (0; 0)$ bằng màu $i \equiv \min\{v_2(x), v_2(y)\} \pmod{n}$.

**Bài toán 8.** *Đa giác đều $9$ cạnh tô các đỉnh bằng 2 màu xanh hoặc đỏ. Chứng minh tồn tại hai tam giác cùng diện tích có tất cả $6$ đỉnh cùng màu.*
*Gợi ý.* Theo Dirichlet có $5$ đỉnh cùng màu tạo $C_5^3 = 10$ tam giác; xét $9$ phép quay quanh tâm góc $\dfrac{k2\pi}{9}$ cho $90 > C_9^3 = 84$ vị trí, suy ra tồn tại hai tam giác cùng màu là ảnh của nhau qua phép quay.

**Bài toán 9.** *Có $200$ điểm phân biệt trên một đoạn thẳng gồm $100$ đen và $100$ đỏ sao cho điểm đầu trái và điểm cuối phải đều đen. Chứng minh có thể xóa một vài điểm liên tiếp (không phải tất cả) sao cho trong chúng số điểm đen bằng số điểm đỏ.*
*Gợi ý.* Đặt $S_k$ là hiệu số điểm đen trừ số điểm đỏ trong $k$ điểm đầu tiên từ trái sang phải. Ta có $S_1 = 1,\ S_{199} = -1$ và $\lvert S_{k+1} - S_k \rvert = 1$, nên tồn tại $l \in \{2, \ldots, 198\}$ để $S_l = 0$.
