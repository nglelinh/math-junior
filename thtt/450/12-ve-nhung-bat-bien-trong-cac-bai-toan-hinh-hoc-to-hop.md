---
layout: thtt_article
title: "Về những bất biến trong các bài toán hình học tổ hợp"
slug: "12-ve-nhung-bat-bien-trong-cac-bai-toan-hinh-hoc-to-hop"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Đỗ Minh Khoa (Warszawa, Ba Lan)"
issue: 450
month: "12"
year: 2014
magazine_pages: "27–29"
pages: "27–29"
lang: vi
permalink: /thtt/450/12-ve-nhung-bat-bien-trong-cac-bai-toan-hinh-hoc-to-hop/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/photos/header-tim-hieu-sau-them.webp' | relative_url }}" alt="Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

*Trong những năm gần đây, bài toán liên quan đến hình học tổ hợp xuất hiện nhiều trong các kỳ thi học sinh giỏi Quốc gia, Vùng, Khu vực, Châu lục, và Quốc tế IMO. Bài báo này giới thiệu cơ sở của hình học tổ hợp và phương pháp bất biến qua ba phần: Phần I — bài toán về hình phẳng; Phần II — bài toán về hình khối; Phần III — tuyển chọn các bài toán và bài toán mở liên quan.*

## PHẦN I: Bài toán về hình phẳng

### 1. Mở đầu

Hình học tổ hợp và hình học rời rạc là hai lĩnh vực của hình học nghiên cứu những tính chất tổ hợp và các phương pháp kiến thiết cho các đối tượng hình học rời rạc (điểm, đường thẳng, mặt phẳng, đường tròn, mặt cầu, đa diện, đa giác,...). Hình học rời rạc giao thoa với hình học lồi, hình học tính toán, hình học hữu hạn, tối ưu tổ hợp, hình học số, hình học vi phân rời rạc, lý thuyết đồ thị và topo tổ hợp.

Hình học rời rạc hiện đại khởi đầu vào cuối thế kỷ 19, dù trước đó Cauchy và Kepler đã có những nghiên cứu về khối đa diện và lát cắt phẳng; tiếp theo là mật độ gói hình tròn (Thue), hình dạng chiếu (Reye, Steinitz), hình học của những số (Minkowski), và tô màu bản đồ (Tait, Heawood, Hadwiger).

### 2. Bài toán trong mặt phẳng

**Bài toán 2.1.** *Một thanh sô cô la được chia thành 64 miếng vuông hình bàn cờ $8 \times 8$. Cần phải bẻ ít nhất bao nhiêu lần (theo mạch chia và không chồng các miếng lên nhau) để có được 64 miếng?*

**Lời giải.** Sau mỗi lần bẻ số miếng tăng thêm đúng 1. Để từ 1 miếng có 64 miếng, ta cần bẻ đúng $63$ lần. $\square$

---

**Bài toán 2.2.** *Bàn cờ ô vuông $8 \times 8$ được phủ bằng các thanh hình chữ nhật $1 \times 3$ (không chồng lên nhau). Hỏi các ô ở vị trí như thế nào sẽ không bị phủ? (Cần tối đa 21 thanh $1 \times 3$, phủ tối đa 63 ô, luôn có một ô trống).*

**Chứng minh.** Tô màu như Hình 1 với $(r, w, b) := (\text{đỏ, trắng, xanh})$. Mỗi thanh $1 \times 3$ phủ đúng 3 ô gồm đủ 3 màu. Sau khi phủ 21 thanh, số ô mỗi màu đã phủ đều là 21. Vì trên bảng $8 \times 8$ theo cách tô Hình 1 có 22 ô trắng (hoặc kiểm tra số lượng từng màu theo đường chéo), ô còn trống buộc phải có màu trắng. Áp dụng phép đối xứng và quay $90^\circ$ bàn cờ, ta xác định được đúng 4 vị trí có thể còn trống là $(3,3), (3,6), (6,3), (6,6)$. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/figures/fig-12-h1-grid8x8-rwb.svg' | relative_url }}" alt="Hình 1 — Tô màu r, w, b cho bàn cờ 8x8">
  <figcaption>Hình 1</figcaption>
</figure>

*Nhận xét 2.3.* Ngoài bất biến màu, ta cũng có thể dùng bất biến số bằng cách đánh số các ô.

---

**Bài toán 2.4.** *Dùng những viên gạch $2 \times 2$ và $3 \times 3$ để lát sân kích thước $n \times n$ ($n \ge 2$). Xác định điều kiện của sân $n \times n$ để lát được mà không phải cắt gạch?*

**Lời giải.**
- Nếu $n$ chẵn thì lát được hoàn toàn bằng gạch $2 \times 2$.
- Nếu $n = 3k$ thì lát được hoàn toàn bằng gạch $3 \times 3$.
- Ta chứng minh nếu $n$ lẻ và không chia hết cho 3 thì không thể lát kín. Chẳng hạn với $n = 7$, tô màu đỏ cho các cột lẻ ($4 \times 7 = 28$ ô) và xanh cho các cột chẵn ($3 \times 7 = 21$ ô). Mỗi viên $2 \times 2$ phủ 2 ô đỏ và 2 ô xanh (hiệu bằng $0$); mỗi viên $3 \times 3$ phủ 3 đỏ – 6 xanh hoặc 6 đỏ – 3 xanh (hiệu là bội của $3$). Nếu lát kín thì hiệu tổng số ô đỏ và ô xanh phải chia hết cho 3, mâu thuẫn vì $28 - 21 = 7 \not\mathrel{\vdots} 3$. Với $n \ne 7$ chứng minh tương tự.
Vậy kích thước sân phải là $2k \times 2k$ hoặc $3k \times 3k$. $\square$

---

**Bài toán 2.5.** *Có thể chia bàn cờ $10 \times 10$ thành các hình có kích thước $1 \times 4$ không?*

**Lời giải.** Tô màu trắng–đen bàn cờ $10 \times 10$ theo các khối $2 \times 2$ xen kẽ như Hình 2. Mỗi thanh $1 \times 4$ luôn chứa đúng 2 ô đen và 2 ô trắng. Mặt khác, tổng số ô đen bằng $13 \times 4 = 52$ và tổng số ô trắng bằng $48$, mâu thuẫn!

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/figures/fig-12-h2-grid10x10-2x2.svg' | relative_url }}" alt="Hình 2 — Tô màu 2x2 cho bàn cờ 10x10">
  <figcaption>Hình 2. Tô màu $2 \times 2$ cho bàn cờ $10 \times 10$</figcaption>
</figure>

*Ghi chú:* Bạn đọc có thể tham khảo cách tô màu đen–trắng theo đường chéo ở Hình 3, trong đó mỗi thanh $1 \times 4$ chứa đúng một ô đen. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/figures/fig-12-h3-grid10x10-diag.svg' | relative_url }}" alt="Hình 3 — Cách tô màu đường chéo cho bàn cờ 10x10">
  <figcaption>Hình 3. Một cách tô màu cho bàn cờ $10 \times 10$</figcaption>
</figure>

---

**Bài toán 2.6.** *Sảnh hình chữ nhật $m \times n$ của một tòa nhà được lát bằng một số viên gạch kích thước $2 \times 2$ và $1 \times 4$. Nếu bị vỡ một số lẻ viên $2 \times 2$ thì có thể lát thay thế bằng các viên $1 \times 4$ không?*

**Lời giải.** Tô màu đỏ tất cả các ô ở vị trí `(lẻ, lẻ)` (Hình 4), các ô còn lại để trắng. Mỗi viên $2 \times 2$ chứa đúng 1 ô đỏ, còn mỗi viên $1 \times 4$ chứa $0$ hoặc $2$ ô đỏ (số chẵn). Do đó nếu vỡ một số lẻ viên $2 \times 2$ thì cần thay thế một số lẻ ô đỏ, điều này không thể thực hiện chỉ bằng các viên $1 \times 4$. Vậy câu trả lời là phủ định. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/figures/fig-12-h4-grid-odd-odd.svg' | relative_url }}" alt="Hình 4 — Tô màu các ô (lẻ, lẻ)">
  <figcaption>Hình 4</figcaption>
</figure>

---

**Bài toán 2.7.** *Cho $2n$ số thực đôi một khác nhau $a_1, a_2, \dots, a_n;\, b_1, b_2, \dots, b_n$. Viết vào bảng $n \times n$ sao cho ô $(i, j)$ ghi số $a_i + b_j$. Chứng minh rằng nếu tích tất cả các số trên mỗi cột bằng nhau thì tích tất cả các số ở mỗi hàng cũng bằng nhau.*

**Lời giải.** Tích các số ở cột thứ $j$ là $\pi_j = (b_j + a_1)(b_j + a_2)\dots(b_j + a_n) = C$ (hằng số). Xét đa thức $P(x) = (x + a_1)(x + a_2)\dots(x + a_n)$ và $G(x) = P(x) - C$. Vì $G(x)$ bậc $n$, hệ số cao nhất bằng $1$ và có $n$ nghiệm phân biệt $b_1, b_2, \dots, b_n$ nên:
$$(x + a_1)(x + a_2)\dots(x + a_n) - C = (x - b_1)(x - b_2)\dots(x - b_n).$$
Thay $x = -a_j$ ($j = 1, \dots, n$) ta được $-C = (-1)^n(a_j + b_1)(a_j + b_2)\dots(a_j + b_n)$, suy ra tích các số ở hàng $j$ luôn bằng $(-1)^{n+1}C$ (không phụ thuộc $j$). $\square$

---

**Bài toán 2.8.** *Trong bàn cờ ô vuông $n \times n$ viết tất cả các số từ $1$ đến $n^2$. Chứng minh rằng tồn tại hai ô kề nhau (có chung cạnh) mà hiệu hai số được ghi ở đó lớn hơn hoặc bằng $n$.*

**Chứng minh.** Giả sử ngược lại, hiệu hai ô kề nhau bất kỳ đều $\le n - 1$. Đặt $A_k = \{1, 2, \dots, k\}$, $B_k = \{k + 1, \dots, k + n - 1\}$, $C_k = \{k + n, \dots, n^2\}$ ($k = 1, \dots, n^2 - n$). Không có ô nào thuộc $A_k$ kề với ô thuộc $C_k$, nên $B_k$ là "lớp đệm" giữa $A_k$ và $C_k$. Vì $|B_k| = n - 1 < n$, với mỗi $k$ tồn tại ít nhất một hàng và một cột không chứa phần tử nào của $B_k$ (tức là hoàn toàn thuộc $A_k$ hoặc hoàn toàn thuộc $C_k$).
- Với $k = 1$, có hàng và cột hoàn toàn thuộc $C_1$.
- Với $k = n^2 - n$, có hàng và cột hoàn toàn thuộc $A_{n^2 - n}$.
Xét $m$ nhỏ nhất để có hàng và cột hoàn toàn thuộc $A_m$. Khi đó các số từ $C_{m-1}$ điền đầy một hàng và một cột, suy ra giao của hàng/cột này với hàng/cột của $A_m$ cho phần tử thuộc $A_m \cap C_{m-1}$, mâu thuẫn vì $A_m \cap C_{m-1} = \varnothing$. $\square$

---

**Bài toán 2.9.** *Có $m \times n$ người lính đứng thành $m$ hàng ngang và $n$ hàng dọc. Chứng minh rằng trong bất kì 37 người nào đó luôn tồn tại 10 người đứng không liền kề nhau (không cùng hàng, cột, hoặc liền đỉnh).*

**Lời giải.** Tô bảng $m \times n$ bằng 4 màu theo tính chẵn lẻ của `(hàng, cột)` như Hình 5: `(lẻ, lẻ)` trắng, `(lẻ, chẵn)` hồng, `(chẵn, lẻ)` xanh, `(chẵn, chẵn)` đỏ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/figures/fig-12-h5-grid-4colors.svg' | relative_url }}" alt="Hình 5 — Tô 4 màu cho bảng m x n">
  <figcaption>Hình 5</figcaption>
</figure>

Theo nguyên lí Dirichlet, trong 37 người lính luôn có ít nhất $\lceil 37 / 4 \rceil = 10$ người đứng ở các ô cùng màu. Do các ô cùng màu không kề cạnh và không kề đỉnh nên 10 người này thỏa mãn yêu cầu bài toán. $\square$

*(Kì sau đăng tiếp)*
