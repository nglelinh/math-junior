---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 264)"
slug: "12-giai-bai-ky-truoc-264"
section: "Giải bài kì trước"
author: "Tòa soạn TH&TT"
issue: 268
month: "10"
year: 1999
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/268/12-giai-bai-ky-truoc-264/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/268/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/264

**Đề bài.** Tìm dãy số tự nhiên liên tiếp nhiều số hạng nhất sao cho mỗi số hạng trong dãy là tổng của 2 số nguyên tố.

**Lời giải.** *(của Nguyễn Hoa Cương, $9^{14}$, THCS Thái Nguyên, Nha Trang, Khánh Hòa).*

Vì mỗi số hạng của dãy là tổng của 2 số nguyên tố nên mỗi số lẻ trong dãy là tổng của 2 và một số nguyên tố lẻ.

Giả sử dãy các số lẻ trong dãy số tự nhiên này là $x_1 = 2 + p$, $x_2 = 2 + p + 2$, $x_3 = 2 + p + 4$, v.v... và $p, p + 2, p + 4$ cũng là những số nguyên tố lẻ liên tiếp. Vậy trong 3 số đó phải có một số chia hết cho 3. Suy ra $p = 3$. Từ đó có $p + 2 = 5$, $p + 4 = 7$, $p + 6 = 9$ (không phải số nguyên tố).

Vậy dãy số lẻ trong dãy số tự nhiên này chỉ có nhiều nhất 3 số hạng $x_1 = 2 + 3 = 5$, $x_2 = 2 + p + 2 = 7$ và $x_3 = 2 + p + 4 = 9$.

Thêm nữa ta cũng có $4 = 2 + 2$, $6 = 3 + 3$, $8 = 3 + 5$ và $10 = 3 + 7$.

Từ đó ta thấy dãy số trên có nhiều số hạng hơn dãy số thỏa mãn đề bài mà dãy số lẻ chỉ gồm 2 số lẻ liên tiếp.

Vậy dãy số tự nhiên liên tiếp có nhiều số hạng nhất thỏa mãn bài toán là: $4, 5, 6, 7, 8, 9, 10$.

**Nhận xét.** Rất nhiều bạn có lời giải đúng, tiêu biểu là các bạn đến từ Sơn La, Thái Nguyên, Phú Thọ, Vĩnh Phúc, Hà Nội, Hải Phòng, Hải Dương, Nghệ An, Đắc Lắc, Tây Ninh *(Chu Tiến Dũng, Nguyễn Trung Kiên, Vương Quốc Tuấn, Hoàng Xuân Quang, Nguyễn Đức Minh, Vũ Ngọc Minh, Phạm Thành Trung, Nguyễn Thành Vinh, Trịnh Thị Phúc, Đào Duy Bình...)*. — *TỐ NGUYÊN*

## Bài T2/264

**Đề bài.** Giải phương trình:
$$\frac{(x - 1)^4}{(x^2 - 3)^2} + (x^2 - 3)^4 + \frac{1}{(x - 1)^2} = 3x^2 - 2x - 5.$$

**Lời giải.** *(Dựa theo bạn Hoàng Ngọc Minh, THCS Việt Trì, Phú Thọ).*

Trước hết ta có tập xác định là $\mathbb{R} \setminus \{1, \pm\sqrt{3}\}$.

Đặt $a = (x - 1)^2$; $b = x^2 - 3$ $(*)$, phương trình đã cho trở thành:
$$\frac{a^2}{b^2} + b^4 + \frac{1}{a} = a + 2b \tag{1}$$
$$\iff \left(\frac{a}{b} - b^2\right)^2 + (b^2 - 1)^2 + (b - 1)^2 + \frac{(a - 1)^2}{a} = 0.$$
*(Lưu ý bản in ghi nhầm dấu $=$ trước phân thức cuối cùng thay cho dấu $+$.)*

Hiển nhiên mỗi hạng tử ở vế trái đều không âm nên vế này bằng $0$ khi và chỉ khi mọi hạng tử đều bằng $0$. Điều đó xảy ra khi và chỉ khi $a = b = 1$. Thay vào $(*)$ được nghiệm $x = 2$, thuộc tập xác định. Vậy phương trình có nghiệm là $x = 2$.

**Nhận xét.**
1) Bài này còn có nhiều cách giải khác. Bạn Phạm Gia Vĩnh Anh (9 Chuyên Toán PTTH NK Trần Phú Hải Phòng) đã từ $(1)$ thêm $a + b^2$ vào hai vế và để ý các bất đẳng thức: $\dfrac{a^2}{b^2} + b^2 \ge 2a$; $a + \dfrac{1}{a} \ge 2$, dẫn đến bất phương trình tích:
$$0 \ge (b - 1)^2\big[(b + 1)^2 + 1\big].$$
Bạn Đỗ Quang Trí (9/4 THCS Nguyễn Bỉnh Khiêm, Biên Hòa, Đồng Nai) thì áp dụng bất đẳng thức Svác đối với vế trái ở trên để đi đến bất đẳng thức:
$$\frac{a^2}{b^2} + \frac{b^4}{1} + \frac{1}{a} \ge \frac{(a + b^2 + 1)^2}{b^2 + 1 + a} = a + b^2 + 1 \ge a + 2b \tag{2}$$
rồi dựa vào điều kiện xảy ra dấu bằng để tìm nghiệm. Bạn Lê Thanh Tùng (9A2, THCS Lê Văn Tám Ninh Thuận) lại đi tới $(2)$ bằng cách dựa vào công thức Côsi để có hai bất đẳng thức cùng chiều rồi cộng các vế tương ứng lại.

2) Có 58 bài giải, trong đó có hai bài trả lời vô nghiệm (!), còn lại đều giải đúng; nhiều bạn có lời giải tốt từ Nam Định, Khánh Hòa, Hà Nội, Phú Thọ, Vĩnh Phúc, Hà Tây, Hưng Yên, Quảng Nam, Đà Nẵng. — *ĐẶNG VIỄN*

## Bài T3/264

**Đề bài.** Giả sử $a, b, c$ là các số dương và $x, y, z$ là các số thuộc đoạn $\left[0, \dfrac{1}{2}\right]$ thỏa mãn $a + b + c = x + y + z = 1$. Chứng minh rằng:
$$ax + by + cz \ge 8abc.$$
Đẳng thức xảy ra khi nào?

**Lời giải.** Không mất tính tổng quát có thể coi $a \le b \le c$. Ta có $4ab \le (a + b)^2 = (1 - c)^2$. Suy ra $8abc \le 2c(1 - c)^2$.

Do $4c(1 - c) \le 1$ nên:
$$8abc \le \frac{1 - c}{2}. \tag{1}$$
Đẳng thức xảy ra $\iff a = b = \dfrac{1}{4}$; $c = \dfrac{1}{2}$.

Theo giả thiết $x, y \in \left[0, \dfrac{1}{2}\right]$ nên:
$$cz = c\left(\frac{1}{2} - x\right) + c\left(\frac{1}{2} - y\right) \ge a\left(\frac{1}{2} - x\right) + b\left(\frac{1}{2} - y\right) = \frac{a + b}{2} - (ax + by) = \frac{1 - c}{2} - (ax + by).$$
Hay:
$$ax + by + cz \ge \frac{1 - c}{2}. \tag{2}$$
Từ $(1)$ và $(2)$ ta có ngay đpcm.

Đẳng thức xảy ra (với $a \le b \le c$) $\iff a = b = \dfrac{1}{4}$; $c = \dfrac{1}{2}$; $x = y = \dfrac{1}{2}$; $z = 0$.

**Nhận xét.** Nhiều bạn ở Phú Thọ, Hải Phòng, Hải Dương, Nam Định, Vĩnh Phúc, Nghệ An, TP Hồ Chí Minh, Thừa Thiên - Huế, Khánh Hòa, Thanh Hóa, Đà Nẵng, Đắc Lắc, Hà Nội có bài giải đúng. — *NGUYỄN VĂN MẬU*

## Bài T4/264

**Đề bài.** Một đường tròn tâm $Q$ tiếp xúc với đoạn thẳng $AB$ tại điểm $C$ nằm giữa $A$ và $B$. Tia $Ax$ tiếp xúc với đường tròn $(Q)$ tại $D$ ($D$ khác $C$). Trên tia $Ax$ lấy điểm $M$. Đường thẳng qua $Q$ vuông góc với $BM$ cắt $CD$ tại $E$. Tia $AE$ cắt $BM$ tại $F$. Chứng minh rằng điểm $F$ luôn nằm trên một tia cố định khi $M$ ($M$ khác $A$) di động trên tia $Ax$.

**Lời giải.** Kẻ qua $E$ đường thẳng $GH$ song song với $BM$, ta có $GH \perp EQ$ $(1)$. Suy ra $DQEG$, $EQHC$ là các tứ giác nội tiếp được.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/268/figures/fig-12-t4-264.svg' | relative_url }}" alt="Hình vẽ Bài T4/264">
  <figcaption>Hình vẽ Bài T4/264</figcaption>
</figure>

Từ đó $\angle DQG = \angle DEG = \angle CEH = \angle CQH$. Lại có $DQ = CQ$. Do đó $\triangle DQG = \triangle CQH$.

Suy ra $QG = QH$. Cùng với $(1)$ suy ra $GE = EH$. Lại có $GH \parallel MB$ nên dễ thấy $BF = MF$. Gọi $I$ là trung điểm của $AB$. Ta có $FI \parallel Ax$. $Ax$ cố định và $I$ cố định nên $F$ luôn nằm trên tia $Iy$ cố định song song với $Ax$.

**Nhận xét.** Nhiều bạn ở Sơn La, Vĩnh Phúc, Bắc Ninh, Hải Dương, Hải Phòng, Hà Nội, Nam Định, Thanh Hóa, Hà Tĩnh, Quảng Bình, Quảng Ngãi, Đắc Lắc giải tốt bài này. — *VŨ KIM THỦY*

## Bài T5/264

**Đề bài.** Cho tam giác $ABC$ với $AB > AC$ và các trung tuyến $BM, CN$. Chứng minh rằng:
$$\frac{1}{2}(AB - AC) < BM - CN < \frac{3}{2}(AB - AC).$$

**Lời giải.** Ta sẽ sử dụng bổ đề quen thuộc sau (chứng minh dễ dàng):

*Bổ đề.* Cho tam giác $ABC$ với các trung tuyến $AP, BM, CN$:
1) Nếu $AB > AC$ thì $BM > CN$.
2) Tồn tại một tam giác có độ dài ba cạnh bằng $AP, BM, CN$ với độ dài các trung tuyến tương ứng bằng $\dfrac{3}{4}BC, \dfrac{3}{4}CA, \dfrac{3}{4}AB$.

Trở lại bài toán của ta (Hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/268/figures/fig-12-t5-264.svg' | relative_url }}" alt="Hình vẽ Bài T5/264">
  <figcaption>Hình vẽ Bài T5/264</figcaption>
</figure>

Gọi $G$ là giao điểm của $AP$ và $BM$ *(bài in ghi $AM$ và $BN$)*.

Vì $AB > AC$ nên dễ dàng chứng minh được: $\angle BAG < \angle CAG$. Gọi $C'$ là điểm đối xứng của $C$ qua $AG$ thì $GC'$ phải cắt đường thẳng $AB$ (tại điểm $E$). Xét các cạnh của $\triangle AEC'$ và $\triangle BEG$ ta có:
$$\begin{aligned}
AB + GC' > AC' + GB &\implies AB + GC > AC + GB \\
&\implies AB - AC > \frac{2}{3}(BM - CN) \\
&\implies \frac{3}{2}(AB - AC) > BM - CN. \tag{1}
\end{aligned}$$

Áp dụng kết quả $(1)$ với tam giác có độ dài ba cạnh bằng $AP, BM, CN$ và các trung tuyến có độ dài bằng $\dfrac{3}{4}BC, \dfrac{3}{4}CA, \dfrac{3}{4}AB$ (tam giác này tồn tại theo bổ đề và có $BM > CN$) ta có:
$$\frac{3}{2}(BM - CN) > \frac{3}{4}AB - \frac{3}{4}AC \implies BM - CN > \frac{1}{2}(AB - AC). \tag{2}$$

Từ $(1)$ và $(2)$ suy ra đpcm.

**Nhận xét.**
1) Có 79 bạn tham gia giải bài này trong đó có 11 bạn giải sai. Sai lầm chủ yếu của các bạn này là thực hiện phép trừ hai bất đẳng thức cùng chiều.
2) Một số bạn chứng minh bất đẳng thức $\dfrac{1}{2}(AB - AC) < BM - CN$ thông qua bổ đề: *Cho tứ giác $ABCD$; $M$ là một điểm thuộc đoạn $AB$. Khi đó $MC + MD < \max\{AC + AD, BC + BD\}$* (đã chứng minh trên báo THVTT số 197, tháng 11/1993).
3) Ngoài lời giải thuần túy hình học trên, đa số các bạn có lời giải mang nhiều màu sắc đại số với việc sử dụng công thức tính độ dài đường trung tuyến qua độ dài ba cạnh.
4) Tiêu biểu có lời giải tốt: Chu Hồng Tú (Nghệ An), Nguyễn Trung Kiên (Thái Nguyên), Nguyễn Minh Đăng, Trần Đoàn Việt (Hà Nội), Vũ Ngọc Minh (Hải Phòng), Trần Vĩnh Hưng (TP Hồ Chí Minh), Vũ Nhật Huy (Vĩnh Phúc). — *NGUYỄN MINH HÀ*

## Bài T6/264

**Đề bài.** Chứng minh rằng tổng các bình phương của tất cả các ước số của số tự nhiên $n$ ($n > 2$) nhỏ hơn $n^2\sqrt{n}$.

**Lời giải.** *(của bạn Nguyễn Dư Thái, 10CT, ĐHKHTN Huế).*

Giả sử $d_1, d_2, \dots, d_m$ là tất cả các ước số của $n$. Khi đó $\dfrac{n}{d_1}, \dots, \dfrac{n}{d_m}$ cũng chính là tất cả các ước của $n$. Ta có:
$$\sum_{i=1}^{m} d_i^2 = \sum_{i=1}^{m} \left(\frac{n}{d_i}\right)^2 = n^2 \sum_{i=1}^{m} \frac{1}{d_i^2} \le n^2\left(\sum_{i=1}^{n} \frac{1}{i^2}\right).$$
Mặt khác:
$$\sum_{i=1}^{n} \frac{1}{i^2} < 1 + \frac{1}{1 \cdot 2} + \dots + \frac{1}{n(n - 1)} = 2 - \frac{1}{n} < \sqrt{n} \quad (\text{vì } n \ge 3).$$
Vậy $\displaystyle\sum_{i=1}^{m} d_i^2 < n^2\sqrt{n}$.

**Nhận xét.**
1) Ta có thể tổng quát hóa bài toán trên như sau: Chứng minh rằng tổng của các lũy thừa bậc $k$ ($k \ge 1$) của tất cả các ước số của $n$ ($n > 2$) bé hơn $n^k\sqrt{n}$. Thật vậy với $k \ge 2$, lập luận tương tự như trên, chú ý rằng $\dfrac{1}{i^k} \le \dfrac{1}{i^2}$ với mọi $i = 1, 2, \dots, n$. Với $k = 1$ bất đẳng thức $\displaystyle\sum_{i=1}^{m} d_i < n\sqrt{n}$ chính là bài tập 4 trang 70 quyển *"Bài giảng Số học"* của NXB Giáo dục.
2) Có rất nhiều bạn tham gia giải bài toán này và có lời giải tốt từ Hải Phòng, Vĩnh Phúc, Hà Nội, Thanh Hóa, Nghệ An, Hải Dương, Huế, Bắc Ninh, TP Hồ Chí Minh, Hà Tĩnh, Khánh Hòa. — *ĐẶNG HÙNG THẮNG*

## Bài T7/264

**Đề bài.** Tìm giá trị lớn nhất của biểu thức $\sqrt{x} + 2\sqrt{y}$, trong đó $x, y$ là các số không âm thỏa mãn $x^3 + y^3 = 1$.

**Lời giải.**

*Cách 1.* Với $\alpha = \dfrac{1}{1 + 2\sqrt[5]{2}}$; $\beta = 2\sqrt[5]{2}\,\alpha$ thì theo bất đẳng thức Côsi ta có:
$$x^3 + 5\alpha \ge 6\sqrt[6]{x^3\cdot\alpha^5} \implies \sqrt{x} \le \frac{x^3 + 5\alpha}{6\sqrt[6]{\alpha^5}}. \tag{1}$$
Tương tự:
$$2\sqrt{y} \le \frac{y^3 + 5\beta}{3\sqrt[6]{\beta^5}}. \tag{2}$$
Từ $(1)$ và $(2)$ ta thấy:
$$F = \sqrt{x} + 2\sqrt{y} \le \frac{x^3 + y^3 + 5(\alpha + \beta)}{6\sqrt[6]{\alpha^5}} = \sqrt[6]{(1 + 2\sqrt[5]{2})^5}.$$
Đẳng thức xảy ra $\iff \begin{cases} x^3 = \alpha \\ y^3 = \beta \\ x^3 + y^3 = 1 \end{cases} \iff \begin{cases} x = \sqrt[3]{\alpha} \\ y = \sqrt[3]{\beta}. \end{cases}$

Vậy $F$ lớn nhất là $(1 + 2\sqrt[5]{2})^{5/6}$.

*Cách 2.* Ta có $y = \sqrt[3]{1 - x^3}$. Vì $x^3 + y^3 = 1$ và $x, y \ge 0$ nên $x \in [0; 1]$. Khi đó:
$$F = \sqrt{x} + 2\sqrt{y} = \sqrt{x} + 2\sqrt[6]{1 - x^3} \quad \text{với } x \in [0, 1].$$
Ta có:
$$F' = \frac{1}{2\sqrt{x}} - \frac{x^2}{(1 - x^3)^{5/6}}.$$
Lập bảng biến thiên của $F$ với $x \in [0; 1]$ thì $F$ lớn nhất khi $x = \dfrac{1}{\sqrt[3]{1 + 2\sqrt[5]{2}}}$ nên cũng có kết quả như trên.

**Nhận xét.**
1) Ngoài hai cách trên, đa số các bạn sử dụng BĐT Bunhiacôpski mở rộng cho 2 bộ số $(\sqrt{x}; 1; 1; 1; 1; 1)$ và $(\sqrt{y}; \sqrt[5]{2}; \sqrt[5]{2}; \sqrt[5]{2}; \sqrt[5]{2}; \sqrt[5]{2})$.
2) Bạn Phạm Hải Huân, Phạm Ngọc Lợi, Trịnh Ngọc Liên (11TT, PTTH Nguyễn Trãi, Hải Dương) nhận xét đúng: bài T7/264 chính là bài T6/189 (3/1993) (chỉ khác là thay giả thiết $x^3 + y^3 \le 1$ bởi $x^3 + y^3 = 1$).
3) Rất nhiều bạn trên cả nước có lời giải tốt; riêng bạn Nguyễn Văn Tiến (12A5, PTTH Lê Trung Kiên, Tuy Hòa, Phú Yên) cho lời giải tốt nhờ phương pháp lượng giác. — *LÊ THỐNG NHẤT*

## Bài T8/264

**Đề bài.** Cho hai đa thức $f(x) = x^4 - (1 + e^2)x^2 + e^2$ và $g(x) = x^4 - 1$ ($e$ là cơ số của lôgarit tự nhiên). Chứng minh rằng với các số dương $a, b$ phân biệt thỏa mãn $a^b = b^a$ thì $f(a) \cdot f(b) < 0$ và $g(a) \cdot g(b) > 0$.

**Lời giải.** Giả sử $a > b$. Từ giả thiết ta có $a^{1/a} = b^{1/b}$.

Xét hàm số $\varphi(x) = x^{1/x}$, $x > 0$. Do $\ln\varphi(x) = \dfrac{\ln x}{x}$ suy ra:
$$\varphi'(x) = \varphi(x) \cdot \frac{1 - \ln x}{x^2}.$$
Từ đó có bảng biến thiên như sau:

| $x$ | $0$ | | $e$ | | $+\infty$ |
| --- | :---: | :---: | :---: | :---: | :---: |
| $\varphi'(x)$ | | $+$ | $0$ | $-$ | |
| $\varphi(x)$ | $0$ | $\nearrow$ | $e^{1/e}$ | $\searrow$ | $1$ |

Từ $\varphi(a) = \varphi(b)$, $a > b$ suy ra rằng $1 < b < e < a$.

Chú ý $f(x) = (x^2 - 1)(x^2 - e^2)$. Bởi vậy $f(b) < 0$ và $f(a) > 0$. Rõ ràng $g(b) > 0$ và $g(a) > 0$. Do đó ta có kết luận của bài toán.

**Nhận xét.** Đây là bài toán dạng cơ bản. Tòa soạn nhận được lời giải của 90 bạn. Hầu hết các bạn đều đưa ra lời giải đúng, rõ ràng, trong đó có bạn Vũ Ngọc Minh, 9T, THCS Chu Văn An, Hải Phòng. — *NGUYỄN MINH ĐỨC*

## Bài T9/264

**Đề bài.** Gọi $P$ là tâm đường tròn nội tiếp tam giác $ABC$. Các tia $AP, BP, CP$ cắt đường tròn $(O, R)$ ngoại tiếp tam giác $ABC$ lần lượt tại $A_1, B_1, C_1$. Chứng minh rằng:
a) $PA_1 + PB_1 + PC_1 \ge PA + PB + PC$;
b) $\dfrac{1}{PA_1} + \dfrac{1}{PB_1} + \dfrac{1}{PC_1} \ge \dfrac{3}{R}$.

**Lời giải.** *(của nhiều bạn).*

Ta sử dụng những hệ thức cơ bản sau:
$$r = 4R \cdot \sin\frac{A}{2} \cdot \sin\frac{B}{2} \cdot \sin\frac{C}{2} \tag{1}$$
$$\frac{3}{2} \ge \sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}. \tag{2}$$

Dễ thấy:
$$PA = \frac{r}{\sin\dfrac{A}{2}}, \quad PB = \frac{r}{\sin\dfrac{B}{2}} \quad \text{và} \quad PC = \frac{r}{\sin\dfrac{C}{2}}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/268/figures/fig-12-t9-264.svg' | relative_url }}" alt="Hình vẽ Bài T9/264">
  <figcaption>Hình vẽ Bài T9/264</figcaption>
</figure>

Do $\angle PBA_1 = \angle A_1BC + \angle PBC = \dfrac{A}{2} + \dfrac{B}{2} = \angle BPA_1$ nên trong $\triangle PBA_1$ ta có $PA_1 = BA_1 = 2R\sin\dfrac{A}{2}$. Tương tự ta có $PB_1 = 2R\sin\dfrac{B}{2}$, $PC_1 = 2R\sin\dfrac{C}{2}$.

a) Sử dụng $(1)$ có:
$$PA_1 + PB_1 + PC_1 \ge PA + PB + PC$$
$$\iff \sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2} \ge 2\sin\frac{A}{2}\sin\frac{B}{2} + 2\sin\frac{B}{2}\sin\frac{C}{2} + 2\sin\frac{C}{2}\sin\frac{A}{2}. \tag{3}$$

Từ $(2)$ ta có:
$$\begin{aligned}
\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}
&= \frac{2}{3}\cdot\frac{3}{2}\left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right) \\
&\ge \frac{2}{3}\left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right)^2 \\
&\ge 2\sin\frac{A}{2}\sin\frac{B}{2} + 2\sin\frac{B}{2}\sin\frac{C}{2} + 2\sin\frac{C}{2}\sin\frac{A}{2}
\end{aligned}$$
do áp dụng bất đẳng thức $(x + y + z)^2 \ge 3(xy + yz + zx)$. Vậy $(3)$ đúng.

b) Sử dụng bất đẳng thức quen thuộc $(x + y + z)\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right) \ge 9$ và $(2)$, ta có:
$$\frac{1}{\sin\dfrac{A}{2}} + \frac{1}{\sin\dfrac{B}{2}} + \frac{1}{\sin\dfrac{C}{2}} \ge 6,$$
và do đó:
$$\frac{1}{PA_1} + \frac{1}{PB_1} + \frac{1}{PC_1} = \frac{1}{2R}\left(\frac{1}{\sin\dfrac{A}{2}} + \frac{1}{\sin\dfrac{B}{2}} + \frac{1}{\sin\dfrac{C}{2}}\right) \ge \frac{3}{R}.$$

Trong cả 2 trường hợp dễ thấy đẳng thức chỉ xảy ra khi $\triangle ABC$ là tam giác đều.

**Nhận xét.** Rất nhiều bạn giải đúng và ngắn gọn. Có một số bạn sử dụng bất đẳng thức Erdös là bất đẳng thức khó chứng minh hơn. Tiêu biểu có lời giải gọn: các bạn ở Buôn Mê Thuột, Vĩnh Phúc, Hà Tây, Thừa Thiên - Huế, Hải Phòng, Quảng Trị, Hà Nội, TP Hồ Chí Minh, Thanh Hóa. — *VŨ ĐÌNH HÒA*

## Bài T10/264

**Đề bài.** Trên cạnh $CD$ của hình tứ diện $ABCD$ lấy điểm $N$ ($N$ khác $C, D$). Kí hiệu $p(XYZ)$ là chu vi tam giác $XYZ$. Chứng minh rằng:
a) $NC \cdot p(DAB) + ND \cdot p(CAB) > CD \cdot p(NAB)$;
b) $\dfrac{NC}{ND} = \left|\dfrac{CA^2 - CB^2}{DA^2 - DB^2}\right|$ khi $NA = NB$.

**Lời giải.**

a) *(của nhiều bạn).* Xét bốn điểm $A, C, D, N$ với $N$ thuộc $CD$, theo bất đẳng thức Ptôlêmê (kẻ $NM \parallel AC$ và cắt $AD$ ở $M$ rồi áp dụng định lí Talét), ta có:
$$NC \cdot DA + ND \cdot CA > CD \cdot NA. \tag{1}$$
Tương tự, ta cũng có:
$$NC \cdot DB + ND \cdot CB > CD \cdot NB. \tag{2}$$
Lại vì $N$ thuộc $CD$ nên $NC + ND = CD$ và ta được:
$$NC \cdot AB + ND \cdot AB = CD \cdot AB. \tag{3}$$
Từ $(1), (2)$ và $(3)$ ta thu được BĐT (a) cần chứng minh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/268/figures/fig-12-t10-264.svg' | relative_url }}" alt="Hình vẽ Bài T10/264">
  <figcaption>Hình vẽ Bài T10/264</figcaption>
</figure>

b) *(Dựa theo Trương Minh Đoan, 9A6, THCS Vũng Tàu và một số bạn khác).* Gọi $H, C'$ và $D'$ lần lượt là hình chiếu của $N, C$ và $D$ trên đường thẳng chứa cạnh $AB$ (xem hình vẽ); thế thì các đường thẳng $NH, CC'$ và $DD'$ cùng song song với một mặt phẳng có phương vuông góc với $AB$. Theo định lí Talét:
$$\frac{\overline{NC}}{\overline{ND}} = \frac{\overline{HC'}}{\overline{HD'}}. \tag{4}$$

Áp dụng định lí thứ hai về đường trung tuyến, trong các tam giác $ABC$ và $ABD$, với $Q$ là trung điểm của $AB$, ta được các hệ thức sau:
$$CA^2 - CB^2 = 2\overline{AB} \cdot \overline{QC'},$$
$$DA^2 - DB^2 = 2\overline{AB} \cdot \overline{QD'}.$$
Từ đó suy ra:
$$\frac{CA^2 - CB^2}{DA^2 - DB^2} = \frac{\overline{QC'}}{\overline{QD'}}. \tag{5}$$

Nếu $NA = NB$ thì $H$ trùng với $Q$, nên từ $(4)$ và $(5)$ ta thu được đẳng thức (b) cần chứng minh.

**Nhận xét.**
1) Cả hai phần (a) và (b) của bài toán đều có thể giải theo nhiều cách khác nhau: phương pháp thông thường (tổng hợp) và phương pháp véctơ. Nói chung, sử dụng phương pháp tổng hợp thì ở phần (a), đa số các bạn sử dụng (hoặc chứng minh) BĐT Ptôlêmê, còn phần (b) thì sử dụng định lí Stiuoa. Áp dụng định lí Stiuoa, vì $N \in [CD]$, ta được các đẳng thức:
$$AC^2 \cdot ND + AD^2 \cdot NC = AN^2 \cdot CD + CD \cdot NC \cdot ND; \tag{6}$$
$$BC^2 \cdot ND + BD^2 \cdot NC = BN^2 \cdot CD + CD \cdot NC \cdot ND. \tag{7}$$
Nếu $NA = NB$ thì từ $(6)$ và $(7)$, ta được:
$$AC^2 \cdot ND + AD^2 \cdot NC = BC^2 \cdot ND + BD^2 \cdot NC$$
hay là:
$$(CA^2 - CB^2)ND = (DB^2 - DA^2)NC. \tag{8}$$
Từ $(8)$ ta được đẳng thức (b) cần tìm.

2) Có thể sử dụng véctơ để chứng minh (b) như sau:
$$CA^2 - CB^2 = (\overrightarrow{NA} - \overrightarrow{NC})^2 - (\overrightarrow{NB} - \overrightarrow{NC})^2 = 2(\overrightarrow{NB} - \overrightarrow{NA})\overrightarrow{NC} = 2\overrightarrow{AB} \cdot \overrightarrow{NC} \quad (\text{vì } NA = NB).$$
Tương tự, $DA^2 - DB^2 = 2\overrightarrow{AB} \cdot \overrightarrow{ND}$. Lại vì $\overrightarrow{NC} \parallel \overrightarrow{ND}$ nên $\overrightarrow{NC} = \dfrac{\overline{NC}}{\overline{ND}}\overrightarrow{ND}$ và do đó, $CA^2 - CB^2 = 2\overrightarrow{AB}\cdot\overrightarrow{NC} = 2\dfrac{\overline{NC}}{\overline{ND}}\overrightarrow{AB}\cdot\overrightarrow{ND}$. Từ đó ta được:
$$\frac{CA^2 - CB^2}{DA^2 - DB^2} = \frac{\overline{NC}}{\overline{ND}},$$
rồi suy ra ngay (b).

3) Trở lại lời giải phần (b) ở trên, ta thấy rằng: $H \equiv Q \iff NA = NB$. Từ đó suy ra mệnh đề đảo của phần (b) bài toán cũng đúng, nghĩa là ta có kết luận sau đây:
$$NA = NB \iff \frac{CA^2 - CB^2}{DA^2 - DB^2} = \frac{\overline{NC}}{\overline{ND}}.$$

4) Nếu đồng thời xảy ra $CA = CB$ và $DA = DB$ thì $(QCD)$ là mặt phẳng trung trực của đoạn $AB$; vì vậy $N$ nhận bất cứ vị trí nào trên đường thẳng $CD$ và do đó (b) luôn luôn đúng.

5) Nhiều bạn ở Hà Nội, Bắc Ninh, Vĩnh Phúc, Hải Dương, Hải Phòng, Hà Tĩnh, Thanh Hóa, Thừa Thiên - Huế, Khánh Hòa, Ninh Thuận, Bà Rịa - Vũng Tàu có lời giải tốt. — *NGUYỄN ĐĂNG PHÁT*

## Bài L1/264

**Đề bài.** Cho mạch điện như hình vẽ. $U$ không đổi; $R_1 = 18R$; $R_2 = 9R$; $R_3 = 4R$; $R_4 = 15R$. Bỏ qua điện trở của dây nối, khóa $K$ và ampe kế. Khi $K$ đóng ampe kế chỉ $3\,\text{A}$, công suất tiêu thụ trên $r$ lớn gấp $4$ lần công suất tiêu thụ cũng trên $r$ khi $K$ mở. Xác định số chỉ của ampe kế khi $K$ mở.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/268/figures/fig-12-l1-264.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L1/264">
  <figcaption>Sơ đồ mạch điện Bài L1/264</figcaption>
</figure>

**Hướng dẫn giải.** Kí hiệu $I_m$, $I_đ$ là cường độ dòng điện mạch chính (qua $r$) khi $K$ mở và khi $K$ đóng. Khi $K$ đóng, dòng điện chỉ chạy qua $r$ và qua ampe kế, nên theo đề bài, $I_đ = I_A = 3\,(\text{A})$.

Mặt khác, theo đề bài:
$$r I_đ^2 = 4 r I_m^2, \quad \text{suy ra } I_m = \frac{I_đ}{2} = 1{,}5\,(\text{A}).$$

Xét mạch khi $K$ mở. Mạch điện $AB$ gồm $r$ mắc nối tiếp với đoạn mạch $MB$, trong đó các điện trở mắc theo sơ đồ: $[(R_1 \parallel R_2)\text{ nt } R_3] \parallel R_4$.

Ta có: $R_{12} = \dfrac{R_1 R_2}{R_1 + R_2} = 6R$; $R_{123} = 10R$; $R_{1234} = R_{MP} = 6R$. Do đó $U_{MP} = I_m \cdot R_{MP} = 9R$
$$\implies I_3 = I_{12} = \frac{U_{MP}}{R_{123}} = 0{,}9\,(\text{A}); \quad U_{12} = U_1 = U_2 = I_3 \cdot R_{12} = 5{,}4R \implies I_1 = \frac{U_1}{R_1} = 0{,}3\,(\text{A}).$$

Vậy $I_A = I_m - I_1 = 1{,}2\,(\text{A})$.

**Nhận xét.** Nhiều em tìm cách tính $r$ theo $R$ và tìm được $r = 6R$ sau đó giải tiếp, nhưng lời giải sẽ dài dòng hơn. Rất nhiều em trên khắp cả nước có lời giải gọn gàng và đúng. — *MAI ANH*

## Bài L2/264

**Đề bài.** Con lắc đơn gồm vật khối lượng $m$ treo vào sợi dây không giãn dài $0{,}9\,\text{m}$. Thả con lắc từ vị trí nằm ngang không có vận tốc ban đầu. Khi lực căng của dây $T = mg$ thì dây treo vật bị đứt. Vật rơi xuống cắm vào đất một khoảng $h' = 5\,\text{cm}$ so với mặt đất. Thời gian từ khi vật chạm đất đến khi dừng lại $t = 0{,}01\,(\text{s})$. Coi lực cản của đất là không đổi. Bỏ qua sức cản không khí, lấy $g = 10\,\text{m/s}^2$. Tính khoảng cách từ vị trí nằm ngang của con lắc đến mặt đất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/268/figures/fig-12-l2-264.svg' | relative_url }}" alt="Hình vẽ Bài L2/264">
  <figcaption>Hình vẽ Bài L2/264</figcaption>
</figure>

**Hướng dẫn giải.** Kí hiệu $h$ là khoảng cách từ vật ở vị trí nằm ngang tới mặt đất, $h_1$ là khoảng cách từ vật ở vị trí dây đứt tới mặt đất và $h_2$ là khoảng cách từ vật ở vị trí nằm ngang đến vị trí dây đứt; $\alpha$ là góc hợp bởi dây treo tại vị trí dây đứt và phương thẳng đứng *(lưu ý trên hình vẽ gốc kí hiệu góc ở phía phương ngang, nhưng các công thức trong lời giải dùng $\alpha$ là góc với phương thẳng đứng)*.

Ta có: $h = h_1 + h_2$ $(1)$. Kí hiệu $v_2$ là thành phần theo phương thẳng đứng của vận tốc của vật khi chạm đất, ta có:
$$v_2 = \frac{2h'}{t} = 10\,\text{m/s}.$$
*(Lưu ý bản in ghi đơn vị nhầm thành $10\,\text{m/s}^2$.)*

Kí hiệu $v_0$ là vận tốc của vật ngay trước khi dây đứt, áp dụng định luật II Niutơn ta có:
$$T - P\cos\alpha = \frac{mv_0^2}{l} \implies T = P\cos\alpha + \frac{mv_0^2}{l}.$$
Khi dây đứt $T = mg$, suy ra:
$$\cos\alpha = 1 - \frac{v_0^2}{gl}. \tag{2}$$

Mặt khác áp dụng định luật bảo toàn cơ năng ta có:
$$v_0^2 = 2gh_2 = 2gl\cos\alpha. \tag{3}$$

Từ $(2)$ và $(3)$ ta suy ra: $\cos\alpha = \dfrac{1}{3}$ và $v_0 = \sqrt{6}\,\text{m/s}$, và từ đó $h_2 = l\cos\alpha = 0{,}3\,\text{m}$. Xem rằng ngay sau khi dây đứt vận tốc của vật vẫn bằng $\vec{v}_0$, thành phần theo phương thẳng đứng của vận tốc đó bằng:
$$v_1 = v_0\sin\alpha = \sqrt{6}\cdot\frac{2\sqrt{2}}{3} = \frac{4\sqrt{3}}{3}\,\text{m/s},$$
từ đó ta tìm được:
$$h_1 = \frac{v_2^2 - v_1^2}{2g} \approx 4{,}73\,\text{m}.$$

Do đó: $h = h_1 + h_2 \approx 5{,}03\,\text{m}$.

*Ghi chú:* Để việc giải bài toán được thuận tiện đáng lẽ đề bài phải nói rõ là: vận tốc của vật vẫn được giữ nguyên khi dây đứt. Hơn nữa $h'$ phải được hiểu là khoảng cách từ vị trí vật dừng lại đến mặt đất, bởi vì thực tế là vật cắm xiên vào đất.

**Nhận xét.** Rất nhiều em trên cả nước có lời giải đúng và gọn. — *MAI ANH*

## Đính chính (số 267)

Trong "Đề ra kì này" THVTT số 267 (9/1999) xin sửa lại như sau:
- Bài T7/267 sửa hệ thức ở bản tiếng Anh theo bản tiếng Việt.
- Bài T8/267 thay câu *"Cho số nguyên dương lẻ $a$, chứng minh rằng..."* bằng câu *"Tìm các số nguyên dương lẻ $a$ sao cho..."*.
- Trang 17 dòng 4 từ dưới lên sửa $u, v \in \mathbb{Z}$ thành $u \cdot v \in \mathbb{Z}$.

Thành thật xin lỗi bạn đọc. — *THVTT.*
