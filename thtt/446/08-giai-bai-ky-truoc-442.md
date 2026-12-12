---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 442)"
slug: "08-giai-bai-ky-truoc-442"
section: "Giải bài kì trước"
author: "Việt Hải, Nguyễn Anh Quân, Nguyễn Xuân Bình, Trần Hữu Nam, Phạm Thị Bạch Ngọc, Hoàng Chi, Nguyễn Thanh Hồng, Nguyễn Văn Mậu, Nguyễn Xuân Quang, Đinh Thị Thái Quỳnh"
issue: 446
month: "08"
year: 2014
magazine_pages: "18–23"
pages: "18–23"
lang: vi
permalink: /thtt/446/08-giai-bai-ky-truoc-442/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/photos/header-giai-bai.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/442 (Lớp 6)

*Tìm hai số tự nhiên có dạng $\overline{ab}$ và $\overline{ba}$ ($a \ne b$) thỏa mãn $\dfrac{\overline{ab}}{\overline{ba}} = \dfrac{\overline{a\underbrace{3\dots 3}_{2014}b}}{\overline{b\underbrace{3\dots 3}_{2014}a}}$.*

**Lời giải.** Đặt $c = \overline{\underbrace{3\dots 3}_{2014}0}$, ta có $3c + 10 = 10^{2015}$. Đẳng thức viết lại thành:

$$\frac{10a + b}{10b + a} - 1 = \frac{a(3c + 10) + c + b}{b(3c + 10) + c + a} - 1 \Leftrightarrow \frac{9(a - b)}{10b + a} = \frac{3(a - b)(c + 3)}{3bc + 10b + c + a}.$$

Vì $a \ne b$ nên $\dfrac{3}{10b + a} = \dfrac{c + 3}{3bc + 10b + c + a} \Leftrightarrow 3c = (a + b)c \Leftrightarrow a + b = 3$ (do $c \ne 0$). Vậy $(\overline{ab}, \overline{ba}) \in \{(12, 21); (21, 12)\}$. $\square$

**Nhận xét.** Các bạn có lời giải đúng ở Phú Thọ, Nghệ An, TP. Hồ Chí Minh, Quảng Ngãi. — *VIỆT HẢI*

---

## Bài T2/442 (Lớp 7)

*Cho tổng $A = \dfrac{1}{19^1} + \dfrac{2}{19^2} + \dfrac{3}{19^3} + \dots + \dfrac{2014}{19^{2014}}$. Hãy so sánh $A^{2013}$ và $A^{2014}$.*

**Lời giải.** Rõ ràng $A > 0$ và $A^{2014} - A^{2013} = A^{2013}(A - 1)$, nên ta so sánh $A$ với $1$. Ta có:

$$18A = 19A - A = 1 + \left(\frac{1}{19^1} + \frac{1}{19^2} + \dots + \frac{1}{19^{2013}}\right) - \frac{2014}{19^{2014}} < 1 + B,$$

trong đó $B = \sum_{k=1}^{2013} \dfrac{1}{19^k}$. Lại có $18B = 19B - B = 1 - \dfrac{1}{19^{2013}} < 1 \implies B < \dfrac{1}{18}$. Suy ra $18A < \dfrac{19}{18} \implies A < \dfrac{19}{18^2} < 1$. Vậy $A^{2014} < A^{2013}$. $\square$

**Nhận xét.** Nhiều bạn ở Bình Định, Thanh Hóa, Vĩnh Phúc, Hà Tĩnh, Nghệ An, Quảng Ngãi có lời giải gọn đẹp. — *NGUYỄN ANH QUÂN*

---

## Bài T3/442

*Cho tứ giác $ABCD$ có hai đường chéo $AC$ và $BD$ vuông góc với nhau. Gọi $M, N$ lần lượt là trung điểm của $AB, AD$. Kẻ $ME \perp CD$ tại $E$; $NF \perp BC$ tại $F$. Chứng minh tứ giác $MNEF$ nội tiếp.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/t3-442-tu-giac.svg' | relative_url }}" alt="Hình vẽ giải bài T3/442">
  <figcaption>Hình vẽ giải Bài T3/442</figcaption>
</figure>

Gọi $P, Q$ lần lượt là trung điểm $CD, CB$. Do $AC \perp BD$ nên $MNPQ$ là hình chữ nhật, nội tiếp đường tròn $(O)$ đường kính $MP$ và $NQ$. Mặt khác $\widehat{MEP} = 90^\circ$ và $\widehat{QFN} = 90^\circ$ nên $E, F$ cùng thuộc $(O)$. Suy ra $MNEF$ nội tiếp. $\square$

**Nhận xét.** Mở rộng: với $M \in AB, N \in AD$ sao cho $\dfrac{AM}{AB} = \dfrac{AN}{AD}$ kết quả vẫn đúng. Nhiều bạn có lời giải tốt ở Phú Thọ, Vĩnh Phúc, Hà Nam, Hà Nội, Thanh Hóa, Hà Tĩnh, Quảng Ngãi, TP. HCM, Cần Thơ. — *NGUYỄN XUÂN BÌNH*

---

## Bài T4/442

*Giải phương trình $4x^3 + 4x^2 - 5x + 9 = 4\sqrt[4]{16x + 8}$ (1).*

**Lời giải.** ĐK: $x \ge -\dfrac{1}{2}$. Áp dụng BĐT Cauchy cho 4 số không âm:

$$4\sqrt[4]{16x + 8} = 4\sqrt[4]{2 \cdot 2 \cdot 2 \cdot (2x + 1)} \le 2 + 2 + 2 + (2x + 1) = 2x + 7.$$

Do đó từ (1) suy ra $4x^3 + 4x^2 - 5x + 9 \le 2x + 7 \Leftrightarrow (x + 2)(2x - 1)^2 \le 0$. Vì $x \ge -\dfrac{1}{2}$ nên $x + 2 > 0$, kéo theo $(2x - 1)^2 \le 0 \Leftrightarrow x = \dfrac{1}{2}$. Thử lại thỏa mãn. Vậy $x = \dfrac{1}{2}$. $\square$

**Nhận xét.** Cũng có thể giải bằng nhân liên hợp: $(2x - 1)(2x^2 + 3x - 1) = \dfrac{32(2x - 1)}{(\sqrt[4]{16x + 8} + 2)(\sqrt{16x + 8} + 4)}$. Nhiều bạn có lời giải ngắn gọn. — *TRẦN HỮU NAM*

---

## Bài T5/442

*Cho $x, y, z \in \mathbb{R}$ thỏa mãn $x + y + z = 1$. Chứng minh $44(xy + yz + zx) \le (3x + 4y + 5z)^2$ (1).*

**Lời giải.**
- *Cách 1:* Nhân hai vế BĐT tương đương với $9$: $81x^2 + 144y^2 + 225z^2 - 180xy - 36yz - 126xz \ge 0 \Leftrightarrow (9x - 10y - 7z)^2 + 44(y - 2z)^2 \ge 0$ (luôn đúng). Đẳng thức xảy ra khi $x = \dfrac{1}{2}, y = \dfrac{1}{3}, z = \dfrac{1}{6}$.
- *Cách 2:* Đặt $x = \dfrac{1}{2} + a, y = \dfrac{1}{3} + b, z = \dfrac{1}{6} - a - b$, thu được $(3x + 4y + 5z)^2 - 44(xy + yz + zx) = 12(2a + b)^2 + 33b^2 \ge 0$. $\square$

**Nhận xét.** Tổng quát (bạn *Lê Đức Thịnh*): $((b + c)x + (c + a)y + (a + b)z)^2 \ge 4(ab + bc + ca)(xy + yz + zx)$ với $a, b, c > 0$. — *PHẠM THỊ BẠCH NGỌC*

---

## Bài T6/442

*Chứng minh phương trình $9x^4 + x(12x^2 + 6x - 1) + (x + 1)(9x^2 + 12x + 5) + 1 = 0$ (1) vô nghiệm thực.*

**Lời giải.** Biến đổi:

$$(1) \Leftrightarrow x^2(9x^2 + 12x + 5) + (x + 1)(9x^2 + 12x + 5) + x^2 - x + 1 = 0 \Leftrightarrow (x^2 + x + 1)(9x^2 + 12x + 5) + (x^2 - x + 1) = 0.$$

Vì $x^2 + x + 1 > 0$, $9x^2 + 12x + 5 = (3x + 2)^2 + 1 > 0$ và $x^2 - x + 1 > 0$ với mọi $x \in \mathbb{R}$, phương trình (1) vô nghiệm thực. $\square$

**Nhận xét.** Rất đông các bạn tham gia với nhiều cách phân tích thành tổng các bình phương dương. — *HOÀNG CHI*

---

## Bài T7/442

*Cho tam giác $ABC$ nội tiếp $(O, R)$ với $CA \ne CB; \widehat{ACB} \ne 90^\circ$. Đường tròn tâm $S$ ngoại tiếp $\triangle AOB$ cắt $CA, CB$ tại $M, N$. Gọi $K$ là ảnh đối xứng của $S$ qua $MN$. Chứng minh $SK = R$.*

**Lời giải** *(Theo bạn Nguyễn Long Duy, 11T1, THPT chuyên Hưng Yên)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/t7-442-duong-tron.svg' | relative_url }}" alt="Hình vẽ giải bài T7/442">
  <figcaption>Hình vẽ giải Bài T7/442</figcaption>
</figure>

Sử dụng góc định hướng modulo $\pi$:

$$(MO, MC) \equiv (BO, BA) \equiv (BO, OS) + (OS, BA) \equiv (OB, OS) + \frac{\pi}{2} \equiv (CB, CA) + \frac{\pi}{2} \pmod{\pi}. \tag{1}$$

Mặt khác $(MO, MC) \equiv (MO, BC) + (BC, CA) \pmod{\pi}$ (2). Từ (1), (2) suy ra $MO \perp BC$, nên $MO$ là trung trực của $BC$ và $\triangle BMC$ cân tại $M$.

Xét hai tam giác cân $\triangle SMK$ và $\triangle BSO$:

$$(SM, SK) \equiv (BM, BN) \equiv (BM, BC) \equiv (CB, CM) \equiv (OB, OS) \equiv (BS, BO) \pmod{\pi}.$$

Suy ra $\triangle SMK = \triangle BSO$, dẫn tới $SK = BO = R$. $\square$

**Nhận xét.** Các bạn có lời giải tốt ở Nghệ An, Hà Tĩnh, Quảng Nam, Bình Định. — *NGUYỄN THANH HỒNG*

---

## Bài T8/442

*Cho $x, y, z \in \mathbb{R}$ thỏa mãn $x^2 + y^2 + z^2 = 8$. Tìm GTLN và GTNN của $P = (x - y)^5 + (y - z)^5 + (z - x)^5$.*

**Lời giải.** Giả sử $x \le y \le z$, đặt $a = y - x \ge 0, b = z - y \ge 0$. Áp dụng $a^5 + b^5 \ge \dfrac{(a + b)^5}{2^4}$, ta có:

$$|P| = (z - x)^5 - \left[(y - x)^5 + (z - y)^5\right] \le \left(1 - \frac{1}{2^4}\right)(z - x)^5.$$

Mặt khác $(z - x)^2 \le 2(x^2 + y^2 + z^2) = 16 \implies 0 \le z - x \le 4$. Suy ra $|P| \le \dfrac{15}{16}\cdot 4^5 = 960$, tức $-960 \le P \le 960$. Đạt $\max P = 960$ tại $(-2, 0, 2)$ và $\min P = -960$ tại $(2, 0, -2)$. $\square$

**Nhận xét.** Nhiều bạn ở các tỉnh thành giải đúng bài này. — *NGUYỄN VĂN MẬU*

---

## Bài L1/442

*Đặt điện áp xoay chiều $u = U\sqrt{2}\cos\omega t\text{ (V)}$ vào đoạn mạch $AB$ gồm $L$ ($Z_L = 20\;\Omega$), nhánh song song $(R_0 \parallel R)$ và tụ $C$ ($Z_C = 60\;\Omega$). Điều chỉnh $R$ để công suất tỏa nhiệt trên $R$ đạt cực đại, khi đó công suất trên $R$ gấp đôi công suất trên $R_0$. Hỏi phải điều chỉnh $R$ bằng bao nhiêu để công suất tiêu thụ trên cả đoạn mạch $AB$ lớn nhất?*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/l1-442-mach-dien.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L1/442">
  <figcaption>Sơ đồ mạch điện xoay chiều (Bài L1/442)</figcaption>
</figure>

Công suất tỏa nhiệt trên $R$:

$$\mathcal{P}_R = \frac{U^2 R R_0^2}{(Z_L - Z_C)^2(R + R_0)^2 + R^2 R_0^2} = \frac{U^2 R_0^2}{\left[(Z_L - Z_C)^2 + R_0^2\right]R + \dfrac{(Z_L - Z_C)^2 R_0^2}{R} + 2(Z_L - Z_C)^2 R_0}.$$

Theo BĐT Cauchy, $\mathcal{P}_R$ đạt cực đại khi $R = R_1 = \dfrac{R_0|Z_L - Z_C|}{\sqrt{R_0^2 + (Z_L - Z_C)^2}}$ (1). Khi đó $\mathcal{P}_R = 2\mathcal{P}_{R_0} \implies R_0 = 2R_1$ (2). Từ (1) và (2) suy ra $R_0 = \sqrt{3}(Z_C - Z_L) = 40\sqrt{3}\;\Omega$.

Công suất toàn mạch $AB$ lớn nhất khi điện trở tương đương nhánh song song bằng $|Z_C - Z_L|$:

$$\frac{R_0 R}{R_0 + R} = Z_C - Z_L \implies R = R_2 = \frac{(Z_C - Z_L)R_0}{R_0 - (Z_C - Z_L)} = \frac{40\sqrt{3}}{\sqrt{3} - 1} \approx 94{,}6\;\Omega. \quad \square$$

**Nhận xét.** Hai bạn *Phạm Ngọc Nam* (Nam Định) và *Phạm Ngọc Bách* (Thanh Hóa) có lời giải đúng. — *NGUYỄN XUÂN QUANG*

---

## Bài L2/442 *(Bản in ghi nhầm L2/441)*

*Trộn $500\text{ g}$ nước trà nóng với $500\text{ g}$ nước đá đang tan. Nếu nhiệt độ ban đầu của nước trà lần lượt là a) $85^\circ\text{C}$; b) $75^\circ\text{C}$, hỏi nhiệt độ và khối lượng đá còn lại khi cân bằng nhiệt?*

**Lời giải.** Gọi $t_1$ là nhiệt độ ban đầu nước trà, $t_2$ là nhiệt độ cân bằng. Với $c = 4{,}186 \cdot 10^3\text{ J/(kg}\cdot\text{K)}$ và $L = 3{,}33 \cdot 10^5\text{ J/kg}$, nếu đá tan hết thì $cm(t_1 - t_2) = Lm + cmt_2 \implies t_2 = 0{,}5\left(t_1 - \dfrac{L}{c}\right) \approx 0{,}5(t_1 - 79{,}55)$.

- a) Với $t_1 = 85^\circ\text{C}$: $t_2 = 0{,}5(85 - 79{,}55) = 2{,}72^\circ\text{C} > 0$, nước đá tan hết ($m_{\text{đá còn}} = 0$).
- b) Với $t_1 = 75^\circ\text{C}$: cho $t_2 < 0$ nên đá chưa tan hết, nhiệt độ cân bằng là $t_2 = 0^\circ\text{C}$. Nhiệt lượng trà tỏa ra $Q_1 = 0{,}5 \cdot 4{,}186\cdot 10^3 \cdot 75 = 1{,}57\cdot 10^5\text{ J}$, làm tan $m_1 = \dfrac{Q_1}{L} \approx 0{,}47\text{ kg} = 470\text{ g}$ đá. Lượng đá còn lại là $m_2 = 500 - 470 = 30\text{ g}$. $\square$

**Nhận xét.** Bạn *Nguyễn Thị Thanh Xuân* (Thanh Hóa) có lời giải đúng và chặt chẽ. — *ĐINH THỊ THÁI QUỲNH*
