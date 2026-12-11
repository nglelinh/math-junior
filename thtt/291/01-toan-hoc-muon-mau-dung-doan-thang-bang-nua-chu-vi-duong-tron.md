---
layout: thtt_article
title: "Dựng đoạn thẳng bằng nửa chu vi đường tròn & Lời giải: Đong ít lần nhất"
slug: "01-toan-hoc-muon-mau-dung-doan-thang-bang-nua-chu-vi-duong-tron"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 291
month: "09"
year: 2001
magazine_pages: "Bìa 2, 4"
pages: "Bìa 2, 4"
lang: vi
permalink: /thtt/291/01-toan-hoc-muon-mau-dung-doan-thang-bang-nua-chu-vi-duong-tron/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/291/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Dựng đoạn thẳng bằng nửa chu vi đường tròn

Dùng compa và bút chì, thước thẳng (không có vạch chia) thì *không thể dựng được* đoạn thẳng có độ dài $\pi R$ vì $\pi = 3{,}1416\dots$ là số siêu việt. Tuy nhiên trong thực tiễn (chẳng hạn khi vẽ đồ thị hàm số lượng giác...) nhiều khi phải dựng đoạn thẳng có độ dài gần đúng bằng nửa chu vi đường tròn bán kính $R$ cho trước mà chỉ có dụng cụ vẽ thông thường là compa, bút chì, thước thẳng.

Có thể dựng tam giác $OAB$ vuông tại $O$ (Hình 1) với $OA = R$, $OB = 3R$ thì
$$AB = \sqrt{R^2 + 9R^2} = \sqrt{10}R \approx 3{,}1623\,R.$$
Đoạn thẳng $AB$ gần bằng cung $AC$ với sai số $0{,}021R$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/291/figures/fig-291-01-nua-chu-vi.svg' | relative_url }}" alt="Hình 1: Tam giác vuông OAB với OA = R, OB = 3R">
  <figcaption>Hình 1</figcaption>
</figure>

**Dành cho bạn đọc:** Hãy trình bày cách dựng chính xác hơn cách trên và tương đối đơn giản, bạn sẽ nhận được tặng phẩm.

## Lời giải: Đong ít lần nhất

1) Giả sử các bình $A, B, C$ có dung tích tương ứng là $a, b, c$ lít với $a \le b \le c$. Muốn chuyển ít hơn $c$ lít thì chỉ dùng bình $A$ và $B$ để đong, còn $C$ chỉ là bình chứa.

### Phương pháp xét phương trình nghiệm nguyên

Gọi số lần đổ vào hoặc rót ra khỏi bình $A$ (bình $B$) là số nguyên $u$ dương hoặc âm ($v$ dương hoặc âm). Việc lấy ra $k$ lít khi bình $A, B$ rỗng và $c = 2k \ge a + b$ chuyển về việc giải phương trình nghiệm nguyên:
$$au + bv = k \qquad (*)$$

Phương trình này có nghiệm $(u, v) \iff \text{ƯCLN}(a, b)$ là ước của $k$.

Phương trình $6u + 9v = 8$ vô nghiệm mà $6 + 9 < 16$ nên không thể lấy được $8$ lít khi dùng các bình $6$ lít và $9$ lít.

Phương trình $6u + 11v = 8$ có nghiệm tổng quát là $u = 5 - 11t$, $v = -2 + 6t$ ($t \in \mathbb{Z}$). Gọi $x, y, z$ là số lít đựng trong các bình $6$ lít, $11$ lít, $16$ lít tương ứng (khi không rót). Ứng với nghiệm $u_1 = 5$, $v_1 = -2$ có phương án $(\text{Đ}_1)$ đong không lặp gồm $13$ lần đong (không kể lần cuối cùng dưới đây): $(x, y, z) =$
$$(0, 0, 16) \xrightarrow{u=1} (6, 0, 10) \to (0, 6, 10) \xrightarrow{u=2} (6, 6, 4) \to (1, 11, 4)$$
$$\xrightarrow{v=-1} (1, 0, 15) \to (0, 1, 15) \xrightarrow{u=3} (6, 1, 9) \to (0, 7, 9) \xrightarrow{u=4} (6, 7, 3)$$
$$\to (2, 11, 3) \xrightarrow{v=-2} (2, 0, 14) \to (0, 2, 14) \xrightarrow{u=5} (6, 2, 8) \to (0, 8, 8).$$

Phương án $(\text{Đ}_2)$ ứng với nghiệm $u_2 = -6$, $v_2 = 4$ có $18$ lần đong. Với các nghiệm khác thì số lần đong $> |u| + |v| > 23$. Như vậy bằng cách so sánh vài phương án ứng với $|u| + |v|$ nhỏ ta tìm được phương án có số lần đong ít nhất trong điều kiện lúc đầu các bình $A, B$ đều rỗng và $c = 2k \ge a + b$.

Nhưng nếu lúc đầu bình $A$ hoặc bình $B$ đã đựng không đầy (hoặc khi $a + b > 2k$ thì có thể xảy ra tình huống $(x, y, z)$ có dạng $(a, 2k - a, 0)$ với $2k - a < b$, hoặc $(2k - b, b, 0)$ với $2k - b < a \implies$ trở về trường hợp có bình đựng không đầy), thì còn có các phương án khác nên chưa thể khẳng định về số lần đong ít nhất khi xét các nghiệm của phương trình $(*)$.

### Phương pháp đồ thị

Mỗi tình huống $(x, y, z)$ được biểu thị bởi một điểm nguyên có tọa độ $(x, y)$ trong hệ trục tọa độ $Oxy$. Điều kiện bài toán là:
$$0 \le x \le 6 \quad (1); \qquad 0 \le y \le 11 \quad (2);$$
$$0 \le z \le 16 \quad (3) \iff 0 \le 16 - (x + y) \le 16 \iff 0 \le x + y \le 16 \quad (3').$$

Các điểm nguyên này nằm trong (kể cả biên) hình đa giác $MNPQR$ vì $MR$ ứng với $x = 0$, $MN$ ứng với $y = 0$, $NP$ ứng với $x = 6$, $RQ$ ứng với $y = 11$, $PQ$ ứng với $x + y = 16$, $Mz$ ứng với $x + y = 0$ (Hình 2). Trong bất cứ thời điểm nào (khi không rót) cũng phải xảy ra dấu bằng trong $(1)$ hoặc $(2)$ hoặc $(3')$ nên các điểm nguyên $(x, y)$ luôn nằm trên biên của đa giác $MNPQR$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/291/figures/fig-291-02-dong-nuoc-6-11.svg' | relative_url }}" alt="Hình 2: Đa giác MNPQR và đường gấp khúc đong nước">
  <figcaption>Hình 2</figcaption>
</figure>

Phương án cần tìm là một đường gấp khúc $(\text{Đ})$ đi từ điểm xuất phát $M(0, 0, 16)$ đến một trong $3$ điểm đích là $Y_8(0, 8, 8)$, $S_8(6, 8, 0)$, $S_2(6, 2, 8)$ và các đoạn thẳng của $(\text{Đ})$ nối $2$ điểm biên của $MNPQR$ phải thỏa mãn:
- Khi rót giữa hai bình $B$ và $C$ thì $x$ không đổi nên đoạn này vuông góc với trục hoành.
- Khi rót giữa hai bình $A$ và $C$ thì $y$ không đổi nên đoạn này vuông góc với trục tung.
- Khi rót giữa hai bình $A$ và $B$ thì $x + y$ không đổi nên đoạn này song song với $Mz$.

Để đong không lặp lại thì đường $(\text{Đ})$ không dừng ở mỗi đỉnh quá $1$ lần. Có tất cả $4$ phương án sau đong không lặp lại (Hình 2):
- $(\text{Đ}_1)$: $M \to N \to Y_6 \to S_6 \to T_1 \to X_1 \to Y_1 \to S_1 \to Y_7 \to S_7 \to T_2 \to X_2 \to Y_2 \to S_2$ gồm $13$ lần đong.
- $(\text{Đ}_2)$: $M \to R \to S_5 \to Y_5 \to X_5 \to Q \to P \to Y_{10} \to S_4 \to Y_4 \to X_4 \to T_4 \to S_9 \to Y_9 \to S_3 \to Y_3 \to X_3 \to T_3 \to S_8$ gồm $18$ lần đong.
- $(\text{Đ}_3)$: $M \to N \to P \to Y_{10} \to$ (tiếp tục như $\text{Đ}_2$) gồm $14$ lần đong.
- $(\text{Đ}_4)$: $M \to R \to Q \to P \to Y_{10} \to$ (tiếp tục như $\text{Đ}_2$) gồm $15$ lần đong.

Vậy phương án $(\text{Đ}_1)$ có số lần đong ít nhất.

2) Các bạn tự giải thích theo Hình 3.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/291/figures/fig-291-03-dong-nuoc-hinh3.svg' | relative_url }}" alt="Hình 3: Biểu đồ lưới cho câu 2">
  <figcaption>Hình 3</figcaption>
</figure>

**Xin gửi tặng phẩm cho các bạn sau có lời giải đúng:**
1. Nguyễn Duy Liên, 12A1, THPT Phan Bội Châu, Phan Thiết, Bình Thuận;
2. Chu Đức Cảnh, 11A5, THPT Lương Ngọc Quyến, Tp. Thái Nguyên;
3. Phan Thành Việt, 7D, THCS Lương Thế Vinh, Tx. Tuy Hòa, Phú Yên.

*PHI PHI*
