---
layout: thtt_article
title: "Lời giải Đề thi tuyển sinh vào lớp 10 THPT chuyên Hà Nội – Amsterdam và THPT Chu Văn An, Hà Nội năm học 2006–2007"
slug: "04-loi-giai-de-thi-tuyen-sinh-lop-10-thpt-chuyen-amsterdam-va-chu-van-an-ha-noi"
section: "Thi vào lớp 10"
author: "Vũ Quốc Lương (GV THCS Chu Văn An, Hà Nội) giới thiệu"
issue: 354
month: "12"
year: 2006
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/354/04-loi-giai-de-thi-tuyen-sinh-lop-10-thpt-chuyen-amsterdam-va-chu-van-an-ha-noi/
---

**Môn: TOÁN – TIN** *(Đề thi đăng trên THTT số 353, tháng 11 năm 2006)*

### Bài 1

1. Điều kiện $x \ne 0$. Biến đổi phương trình $(*)$ về dạng:
   $$\left(x^3 - \frac{1}{x^3}\right) - (2a + 1)\left(x - \frac{1}{x}\right) + 2a - 3 = 0.$$
   Đặt $t = x - \dfrac{1}{x}$ suy ra $x^3 - \dfrac{1}{x^3} = t^3 + 3t$. Phương trình trở thành:
   $$t^3 + 3t - (2a + 1)t + 2a - 3 = 0 \iff (t - 1)(t^2 + t - 2a + 3) = 0.$$
   Với $a = 1$, ta có $t^3 - 1 = 0 \iff t = 1$. Khi đó $x - \dfrac{1}{x} = 1 \iff x^2 - x - 1 = 0 \implies x = \dfrac{1 \pm \sqrt{5}}{2}$.
   Lưu ý rằng với mỗi giá trị $t$, phương trình $x^2 - tx - 1 = 0$ có tích hệ số $ac = -1 < 0$ nên luôn có đúng hai nghiệm trái dấu (một nghiệm dương và một nghiệm âm).
2. Do đó, phương trình $(*)$ có nhiều hơn hai nghiệm dương phân biệt khi và chỉ khi phương trình bậc hai $t^2 + t - 2a + 3 = 0$ có hai nghiệm phân biệt khác $1$:
   $$\begin{cases} \Delta = 1 - 4(-2a + 3) > 0 \\ 1^2 + 1 - 2a + 3 \ne 0 \end{cases} \iff \begin{cases} a > \dfrac{11}{8} \\ a \ne \dfrac{5}{2}. \end{cases}$$

### Bài 2

Gọi hai số hạng của dãy là $a$ và $b$ thỏa mãn $a - b = 30000$ $(*)$. Theo định nghĩa dãy số, $a$ chia hết cho $b$, suy ra $(a - b) \;\vdots\; b$, tức là $30000 = 2^4 \cdot 3 \cdot 5^4$ chia hết cho $b$. Vì $b$ là tích của $k$ số nguyên tố đầu tiên nên $b \in \{2;\; 2 \cdot 3;\; 2 \cdot 3 \cdot 5\}$. Thử lần lượt vào $(*)$, ta thu được cặp nghiệm duy nhất: $b = 2 \cdot 3 \cdot 5 = 30$ và $a = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 = 30030$.

### Bài 3

Xét hệ bất phương trình:

$$\begin{cases} \sqrt{2x}\, y^2 - z^4 \ge 7 & (1) \\ \sqrt{-x^2 y^2 + 8xy + 9} - \sqrt{x^2 - 4} \ge 2\left(x + \dfrac{1}{x}\right). & (2) \end{cases}$$

Điều kiện $x \ge 0$ và $x^2 - 4 \ge 0$ cho $x \ge 2$. Mặt khác, $\sqrt{-x^2 y^2 + 8xy + 9} = \sqrt{25 - (xy - 4)^2} \le 5$, nên vế trái của (2) không vượt quá $5$. Nếu $x \ge 3$ thì vế phải $2\left(x + \dfrac{1}{x}\right) > 6$, khiến (2) vô nghiệm. Do $x$ nguyên và $2 \le x < 3$ nên $x = 2$.

Thay $x = 2$ vào (2) suy ra $y = 2$. Thay $x = y = 2$ vào (1) được $z^4 \le 1 \implies z \in \{-1; 0; 1\}$. Vậy hệ có ba nghiệm nguyên $(x; y; z) \in \{(2; 2; -1),\; (2; 2; 0),\; (2; 2; 1)\}$.

### Bài 4

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/figures/ams-bai-4.svg' | relative_url }}" alt="Hình vẽ giải Bài 4 đề thi THPT chuyên Amsterdam và Chu Văn An">
  <figcaption>Hình vẽ Bài 4</figcaption>
</figure>

1. Ta có $\widehat{ACD} = \widehat{CBA}$ (hai góc có cạnh tương ứng vuông góc). Vì $CE$ và $BH$ lần lượt là phân giác của $\widehat{ACD}$ và $\widehat{CBA}$ nên $\widehat{C_1} = \widehat{B_1}$. Do $\widehat{C_1} + \widehat{ECB} = 90^\circ$ suy ra $\widehat{B_1} + \widehat{ECB} = 90^\circ$, tức $BH \perp CE$ (1). Mặt khác $\widehat{AEC} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) nên $AE \perp CE$ (2). Từ (1) và (2) suy ra $AE \parallel BH$.
2. Vì $AF$ là phân giác $\widehat{CAD}$ nên hai cung $\widehat{FC} = \widehat{FD} \implies FC = FD$ (3). Ta có $\widehat{CIF} = \widehat{A_1} + \widehat{C_1} = \dfrac{1}{2}(\widehat{CAB} + \widehat{ACD}) = 45^\circ$ và $\widehat{AFC} = 90^\circ$, nên $\triangle CFI$ vuông cân tại $F$, dẫn đến $FI = FC$ (4).
   Từ (3) và (4) suy ra $FI = FD$, do đó $\triangle FID$ đều $\iff \widehat{AFD} = 60^\circ \iff \widehat{CAD} = 30^\circ \iff \widehat{CAF} = 15^\circ$. Khi đó $DF = FC = AC \sin 15^\circ = AB \cos 30^\circ \sin 15^\circ = R\sqrt{3}\sin 15^\circ$, và:
   $$S_{FID} = \frac{3\sqrt{3}}{4} R^2 \sin^2 15^\circ = R^2 \cdot \frac{6\sqrt{3} - 9}{16}.$$
3. Gọi $M = CE \cap AB$. Trong $\triangle MBC$, $BH$ vừa là đường phân giác vừa là đường cao nên $\triangle MBC$ cân tại $B$, suy ra $H$ là trung điểm $CM$. Suy ra $DH$ là trung tuyến ứng với cạnh huyền của tam giác vuông $CDM$, nên $HD = HC$. Kết hợp giả thiết $HK = HD$ ta có $HC = HK$, suy ra $\triangle CHK$ vuông cân tại $H \implies \widehat{HCK} = 45^\circ$. Từ đó $CK$ là phân giác $\widehat{DCB}$, nghĩa là $K$ là tâm đường tròn nội tiếp tam giác vuông $CDB$. Tương tự, $I$ và $J$ lần lượt là tâm đường tròn nội tiếp các tam giác vuông $ACD$ và $ABC$.
   Áp dụng công thức bán kính đường tròn nội tiếp tam giác vuông, tổng khoảng cách $d_1, d_2, d_3$ từ $I, J, K$ đến $AB$ là:
   $$d_1 + d_2 + d_3 = \frac{AD + CD - AC}{2} + \frac{AC + CB - AB}{2} + \frac{CD + DB - BC}{2} = CD \le CO = R.$$
   Dấu bằng xảy ra khi và chỉ khi $C$ là điểm chính giữa cung $\widehat{AB}$.

### Bài 5

Với mọi $x \in A = \{1, 2, 3, \dots, 2006^{2007}\}$, ta có $1 \le \sqrt[2007]{x} \le 2006$. Chia đoạn $[1; 2006]$ thành $2006$ tập hợp $[1; 2),\; [2; 3), \dots,\; [2005; 2006),\; \{2006\}$. Do có $2007$ số được chọn, theo nguyên lí Dirichlet tồn tại ít nhất hai số $x, y$ có căn bậc $2007$ rơi vào cùng một tập hợp, suy ra $0 < \left|\sqrt[2007]{x} - \sqrt[2007]{y}\right| < 1$.
