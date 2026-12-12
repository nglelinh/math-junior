---
layout: thtt_article
title: "Mở rộng định lý Leibniz và ứng dụng"
slug: "08-mo-rong-dinh-ly-leibniz-va-ung-dung"
section: "Bạn đọc tìm tòi"
author: "Cao Minh Quang (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 535
month: 1
year: 2022
magazine_pages: "35–39"
pages: "35–39"
lang: vi
permalink: /thtt/535/08-mo-rong-dinh-ly-leibniz-va-ung-dung/
---

Định lý Leibniz là một trong những định lý nổi tiếng của hình học sơ cấp, có nhiều ứng dụng đặc biệt trong hình học sơ cấp. Định lý được phát biểu như một bài tập trong sách giáo khoa hình học lớp 10. Trong bài viết này, chúng tôi xin nêu lên một số hướng mở rộng của định lý Leibniz và một vài ứng dụng của định lý nổi tiếng này.

## 1. Định lý Leibniz

*Cho $M$ là một điểm bất kì trong mặt phẳng chứa tam giác $ABC$. Khi đó ta có:*
$$MA^2 + MB^2 + MC^2 = \frac{1}{3}(a^2 + b^2 + c^2) + 3MG^2,$$
*trong đó $G$ là trọng tâm của tam giác và $a, b, c$ là độ dài của ba cạnh $BC, CA, AB$ tương ứng.*

## 2. Mở rộng định lý Leibniz

### a) Hướng thứ 1

**Định lý 1.** *Cho $A_1, A_2, \dots, A_n$ là các điểm trong không gian và $G$ là trọng tâm của hệ điểm này, với mọi điểm $M$ trong không gian, ta có đẳng thức:*
$$\sum_{i = 1}^{n} MA_i^2 = \frac{1}{n} \sum_{1 \le i < j \le n} A_i A_j^2 + nMG^2.$$

**Chứng minh.** Ta có:
$$\sum_{i = 1}^{n} MA_i^2 = \sum_{i = 1}^{n} \overrightarrow{MA_i}^2 = \sum_{i = 1}^{n} (\overrightarrow{MG} + \overrightarrow{GA_i})^2 = \sum_{i = 1}^{n} \left(\overrightarrow{MG}^2 + 2\overrightarrow{MG}\cdot\overrightarrow{GA_i} + \overrightarrow{GA_i}^2\right)$$
$$= \sum_{i = 1}^{n} GA_i^2 + 2\overrightarrow{MG}\sum_{i = 1}^{n} \overrightarrow{GA_i} + nMG^2 = \sum_{i = 1}^{n} GA_i^2 + nMG^2.$$

Chú ý rằng, với mọi $i \ne j,\, i, j = 1, 2, \dots, n$, ta có:
$$GA_i^2 + GA_j^2 = (\overrightarrow{GA_i} - \overrightarrow{GA_j})^2 + 2\overrightarrow{GA_i}\cdot\overrightarrow{GA_j} = A_i A_j^2 + 2\overrightarrow{GA_i}\cdot\overrightarrow{GA_j}.$$

Do đó:
$$\sum_{i = 1}^{n} GA_i^2 = \frac{1}{n - 1} \sum_{1 \le i < j \le n} (GA_i^2 + GA_j^2) = \frac{1}{n - 1}\left(\sum_{1 \le i < j \le n} A_i A_j^2 + 2\sum_{1 \le i < j \le n} \overrightarrow{GA_i}\cdot\overrightarrow{GA_j}\right)$$
$$= \frac{1}{n - 1}\left(\sum_{1 \le i < j \le n} A_i A_j^2 + \left(\sum_{i = 1}^{n} \overrightarrow{GA_i}\right)^2 - \sum_{i = 1}^{n} \overrightarrow{GA_i}^2\right) = \frac{1}{n - 1}\left(\sum_{1 \le i < j \le n} A_i A_j^2 - \sum_{i = 1}^{n} GA_i^2\right).$$

Suy ra: $\displaystyle \sum_{i = 1}^{n} GA_i^2 = \frac{1}{n} \sum_{1 \le i < j \le n} A_i A_j^2$. Từ đó suy ra: $\displaystyle \sum_{i = 1}^{n} MA_i^2 = \frac{1}{n} \sum_{1 \le i < j \le n} A_i A_j^2 + nMG^2$.

### b) Hướng thứ hai

**Định lý 2.** *Cho $A_1, A_2, \dots, A_n$ là các điểm trong không gian và $\alpha_1, \alpha_2, \dots, \alpha_n$ là các số thực có tổng bằng $\alpha$ khác $0$. Giả sử $G$ là tâm tỉ cự của hệ điểm $\{A_1, A_2, \dots, A_n\}$ và hệ số $\{\alpha_1, \alpha_2, \dots, \alpha_n\}$, ta có hệ thức:*
$$\alpha_1 MA_1^2 + \alpha_2 MA_2^2 + \dots + \alpha_n MA_n^2 = \alpha MG^2 + \alpha_1 GA_1^2 + \alpha_2 GA_2^2 + \dots + \alpha_n GA_n^2,$$
*với mọi điểm $M$.*

**Chứng minh.** Vì $G$ là tâm tỉ cự của hệ điểm $\{A_1, A_2, \dots, A_n\}$ ứng với hệ số $\{\alpha_1, \alpha_2, \dots, \alpha_n\}$, ta có $\alpha_1 \overrightarrow{GA_1} + \alpha_2 \overrightarrow{GA_2} + \dots + \alpha_n \overrightarrow{GA_n} = \vec{0}$. Khi đó, với mọi điểm $M$, ta có:
$$\sum_{i = 1}^{n} \alpha_i MA_i^2 = \sum_{i = 1}^{n} \alpha_i \overrightarrow{MA_i}^2 = \sum_{i = 1}^{n} \alpha_i (\overrightarrow{MG} + \overrightarrow{GA_i})^2 = \overrightarrow{MG}^2 \sum_{i = 1}^{n} \alpha_i + 2\overrightarrow{MG}\sum_{i = 1}^{n} \alpha_i \overrightarrow{GA_i} + \sum_{i = 1}^{n} \alpha_i \overrightarrow{GA_i}^2 = \alpha MG^2 + \sum_{i = 1}^{n} \alpha_i GA_i^2.$$

Từ kết quả trên, với $\alpha_1 = \alpha_2 = \dots = \alpha_n = 1$, ta nhận được: $MA_1^2 + MA_2^2 + \dots + MA_n^2 = nMG^2 + GA_1^2 + GA_2^2 + \dots + GA_n^2$.

## 3. Một số kết quả quan trọng từ các định lý (mở rộng)

**Kết quả 1.** Nếu $A_1, A_2, \dots, A_n$ là các điểm nằm trên mặt cầu tâm $O$, bán kính $R$, thì với $M \equiv O$, ta có:
$$OG^2 = R^2 - \frac{1}{n^2} \sum_{1 \le i < j \le n} A_i A_j^2.$$

Từ kết quả này ta suy ra được $\displaystyle \sum_{1 \le i < j \le n} A_i A_j^2 \le n^2 R^2$.

a) Trong tam giác $ABC$, ta luôn có: $OG^2 = R^2 - \dfrac{1}{9}(a^2 + b^2 + c^2)$. Suy ra $a^2 + b^2 + c^2 \le 9R^2$.
b) Trong tứ diện $A_1 A_2 A_3 A_4$, ta luôn có: $OG^2 = R^2 - \dfrac{1}{16}(a^2 + b^2 + c^2 + d^2 + e^2 + f^2)$. Suy ra: $a^2 + b^2 + c^2 + d^2 + e^2 + f^2 \le 16R^2$.

**Kết quả 2.** Sử dụng bất đẳng thức Cauchy – Schwarz, ta có:
$$\sum_{1 \le i < j \le n} \frac{1}{A_i A_j^2} \ge \frac{\left(\frac{n(n - 1)}{2}\right)^2}{\sum_{1 \le i < j \le n} A_i A_j^2} = \frac{n^2(n - 1)^2}{4\sum_{1 \le i < j \le n} A_i A_j^2} \ge \frac{n^2(n - 1)^2}{4n^2 R^2} = \frac{(n - 1)^2}{4R^2}.$$

Từ kết quả này ta suy ra được:
a) Trong tam giác $ABC$, ta luôn có: $\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2} \ge \dfrac{1}{R^2}$.
b) Trong tứ diện $A_1 A_2 A_3 A_4$, ta luôn có: $\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2} + \dfrac{1}{d^2} + \dfrac{1}{e^2} + \dfrac{1}{f^2} \ge \dfrac{9}{4R^2}$.

**Kết quả 3.** Từ kết quả 1, sử dụng bất đẳng thức Cauchy – Schwarz, ta có:
$$\sum_{1 \le i < j \le n} A_i A_j \le \sqrt{\frac{n(n - 1)}{2}}\sqrt{\sum_{1 \le i < j \le n} A_i A_j^2} \le \sqrt{\frac{n(n - 1)}{2}}\, nR.$$

Từ kết quả này ta suy ra được:
a) Trong tam giác $ABC$, ta luôn có: $a + b + c \le 3\sqrt{3}R$.
b) Trong tứ diện $A_1 A_2 A_3 A_4$, ta luôn có: $a + b + c + d + e + f \le 4\sqrt{6}R$.

**Kết quả 4.** Từ kết quả 3, sử dụng bất đẳng thức Cauchy – Schwarz, ta có:
$$\sum_{1 \le i < j \le n} \frac{1}{A_i A_j} \ge \frac{\left(\frac{n(n - 1)}{2}\right)^2}{\sum_{1 \le i < j \le n} A_i A_j} \ge \frac{\left(\frac{n(n - 1)}{2}\right)^2}{\sqrt{\frac{n(n - 1)}{2}}\, nR} = \frac{(n - 1)\sqrt{n(n - 1)}}{2\sqrt{2}R}.$$

Từ kết quả này ta suy ra được:
a) Trong tam giác $ABC$, ta luôn có: $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge \dfrac{\sqrt{3}}{R}$.
b) Trong tứ diện $A_1 A_2 A_3 A_4$, ta luôn có: $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} + \dfrac{1}{d} + \dfrac{1}{e} + \dfrac{1}{f} \ge \dfrac{3\sqrt{6}}{2R}$.

## 4. Một số bài toán ứng dụng

**Bài toán 1** *(Problem 11301, American Mathematical Monthly).* *Chứng minh rằng với mọi số phức $a, b, c$ ta có bất đẳng thức*
$$\left|ab(a^2 - b^2) + bc(b^2 - c^2) + ca(c^2 - a^2)\right| \le \frac{9}{16}(|a|^2 + |b|^2 + |c|^2)^2.$$

**Lời giải.** Với mọi số $a, b, c$ ta có đẳng thức:
$$ab(a^2 - b^2) + bc(b^2 - c^2) + ca(c^2 - a^2) = (b - a)(a - c)(c - b)(a + b + c).$$

Thật vậy, ta có:
$$ab(a^2 - b^2) + bc(b^2 - c^2) + ca(c^2 - a^2) = ab(a^2 - b^2) + bc(b^2 - a^2) + bc(a^2 - c^2) + ca(c^2 - a^2)$$
$$= (b^2 - a^2)(bc - ab) + (c^2 - a^2)(ca - bc) = b(b^2 - a^2)(c - a) + c(c^2 - a^2)(a - b)$$
$$= (b - a)(c - a)(b^2 + ba - c^2 - ca) = (b - a)(a - c)(c - b)(a + b + c).$$

Từ đẳng thức trên, ta viết lại bất đẳng thức cần chứng minh dưới dạng:
$$|(b - a)(a - c)(c - b)(a + b + c)| \le \frac{9}{16}(|a|^2 + |b|^2 + |c|^2)^2.$$

Xét trong mặt phẳng phức, giả sử $O$ là gốc tọa độ, và các điểm $A, B, C$ biểu diễn cho các số phức $a, b, c$. Khi đó, bất đẳng thức trên được biểu diễn dưới dạng:
$$3OG \cdot AB \cdot BC \cdot CA \le \frac{9}{16}(OA^2 + OB^2 + OC^2)^2 \quad (*),$$
trong đó $G$ là trọng tâm của hệ ba điểm $A, B, C$. Sử dụng định lý Leibniz, kết hợp bất đẳng thức AM – GM, ta có:
$$OA^2 + OB^2 + OC^2 = 3OG^2 + \frac{1}{3}AB^2 + \frac{1}{3}BC^2 + \frac{1}{3}CA^2 \ge 4\sqrt[4]{3OG^2 \cdot \frac{1}{3}AB^2 \cdot \frac{1}{3}BC^2 \cdot \frac{1}{3}CA^2}$$
hay $(OA^2 + OB^2 + OC^2)^2 \ge \dfrac{16}{3} \cdot OG \cdot AB \cdot BC \cdot CA$. Bất đẳng thức $(*)$ được chứng minh xong.

**Bài toán 2** *(Thi HSG Tỉnh Vĩnh Long, 1996 – 1997).* *Cho thập giác đều $A_1 A_2 \dots A_{10}$ có độ dài cạnh bằng $a$. Chứng minh rằng với mọi điểm $M$ trên mặt phẳng chứa thập giác đều trên, ta luôn có $\displaystyle \sum_{i = 1}^{10} MA_i^2 \ge 5a^2(3 + \sqrt{5})$.*

**Lời giải.** Gọi $O$ là tâm của đường tròn ngoại tiếp đa giác $A_1 A_2 \dots A_{10}$. Sử dụng định lý 2, ta có:
$$\sum_{i = 1}^{10} MA_i^2 = 10MO^2 + \sum_{i = 1}^{10} OA_i^2 = 10MO^2 + 10R^2 \ge 10R^2.$$

Sử dụng định lý côsin cho tam giác $OA_1 A_2$, chú ý $\widehat{A_1 O A_2} = \dfrac{360^\circ}{10} = 36^\circ$ và $\cos 36^\circ = \dfrac{\sqrt{5} + 1}{4}$, ta có:
$$a^2 = A_1 A_2^2 = R^2 + R^2 - 2R^2\cos 36^\circ = 2R^2(1 - \cos 36^\circ) = \frac{3 - \sqrt{5}}{2}R^2.$$

Suy ra $10R^2 = 5a^2(3 + \sqrt{5})$. Từ đó ta có đánh giá $\displaystyle \sum_{i = 1}^{10} MA_i^2 \ge 5a^2(3 + \sqrt{5})$. Đẳng thức xảy ra khi và chỉ khi $M \equiv O$.

**Bài toán 3** *(Crux Problem 3938).* *Cho tam giác $ABC$ và một đường tròn $(O, R)$. Hãy tìm điểm $P$ thuộc $(O)$ sao cho $PA^2 + PB^2 + PC^2$ đạt giá trị lớn nhất, giá trị nhỏ nhất.*

**Lời giải.** Giả sử $G$ là trọng tâm của tam giác $ABC$. Sử dụng định lý Leibniz, ta có $PA^2 + PB^2 + PC^2 = 3PG^2 + GA^2 + GB^2 + GC^2\ (*)$.

Nếu $G \equiv O$ thì $PG = R$. Khi đó $PA^2 + PB^2 + PC^2$ là một hằng số.

Nếu $G \not\equiv O$ thì đường thẳng $OG$ cắt đường tròn $(O)$ tại các điểm $P_1, P_2$, giả sử $P_1$ gần $G$ hơn so với $P_2$. Khi đó, từ $(*)$, ta suy ra $PA^2 + PB^2 + PC^2$ đạt giá trị lớn nhất khi $P \equiv P_2$, và đạt giá trị nhỏ nhất khi $P \equiv P_1$.

**Bài toán 4** *(Crux Problem 4594).* *Chứng minh rằng với mọi điểm $M$ thuộc đường tròn nội tiếp tam giác $ABC$, ta có hệ thức:*
$$\frac{MA^2}{h_a} + \frac{MB^2}{h_b} + \frac{MC^2}{h_c} = 2R + r,$$
*trong đó $h_a, h_b$ và $h_c$ lần lượt là độ dài các đường cao xuất phát từ các đỉnh $A, B$ và $C$; $R$ và $r$ lần lượt là bán kính đường tròn ngoại tiếp và nội tiếp của tam giác.*

**Lời giải.** Với $S$ là diện tích của tam giác $ABC$, ta có $2S = ah_a = bh_b = ch_c$, với $a, b, c$ lần lượt là độ dài của các cạnh $BC, CA, AB$. Kí hiệu $L$ là vế trái của hệ thức cần chứng minh, ta có
$$L = \frac{MA^2}{h_a} + \frac{MB^2}{h_b} + \frac{MC^2}{h_c} = \frac{aMA^2 + bMB^2 + cMC^2}{2S}.$$

Gọi $I$ là tâm của đường tròn nội tiếp tam giác $ABC$, ta có các hệ thức quan trọng sau: $a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}$ và $aIA^2 + bIB^2 + cIC^2 = abc$. Từ đó, với nhận xét điểm $I$ là tâm tỉ cự của hệ điểm $\{A, B, C\}$ ứng với hệ số $\{a, b, c\}$, sử dụng định lý 2, ta có:
$$aMA^2 + bMB^2 + cMC^2 = (a + b + c)MI^2 + aIA^2 + bIB^2 + cIC^2 = 2pr^2 + abc,$$
với $2p = a + b + c$. Suy ra:
$$L = \frac{2pr^2 + abc}{2S} = \frac{2r \cdot S + 4RS}{2S} = r + 2R.$$

**Bài toán 5** *(Crux Problem 4201).* *Cho $M$ là điểm nằm trong đa giác đều $A_1 A_2 \dots A_n$ nội tiếp đường tròn $(O)$, bán kính $R = 1$. Giả sử $A_k B_k,\, k = 1, 2, \dots, n$ là các dây cung qua đỉnh $A_k$ và điểm $M$. Chứng minh rằng*
$$\frac{A_1 B_1^2 + A_2 B_2^2 + \dots + A_n B_n^2}{n} \ge \frac{4}{1 + OM^2}.$$

**Lời giải.** Phương tích của điểm $M$ đối với đường tròn $(O)$ được xác định bởi $\mathcal{P}_{M/(O)} = \overline{MA_k}\cdot\overline{MB_k},\, k = 1, 2, \dots, n$. Suy ra $MA_k \cdot MB_k = \rho = 1 - OM^2,\, k = 1, 2, \dots, n$. Do đó, với mọi $k = 1, 2, \dots, n$, ta có:
$$A_k B_k^2 = (A_k M + MB_k)^2 = A_k M^2 + 2\rho + \frac{\rho^2}{A_k M^2}.$$

Suy ra: $\displaystyle \sum_{k = 1}^{n} A_k B_k^2 = \sum_{k = 1}^{n} A_k M^2 + \rho^2 \sum_{k = 1}^{n} \frac{1}{A_k M^2} + 2n\rho$.

Mặt khác, sử dụng định lý 2, ta có hệ thức: $\displaystyle \sum_{k = 1}^{n} A_k M^2 = nOM^2 + \sum_{k = 1}^{n} OA_k^2 = n(1 + OM^2)$.

Sử dụng bất đẳng thức Cauchy – Schwarz, dạng Engel, ta có: $\displaystyle \sum_{k = 1}^{n} \frac{1}{A_k M^2} \ge \frac{n^2}{\sum_{k = 1}^{n} A_k M^2}$. Từ đó suy ra:
$$\sum_{k = 1}^{n} A_k B_k^2 \ge n(1 + OM^2) + \frac{n^2(1 - OM^2)^2}{n(1 + OM^2)} + 2n(1 - OM^2) = \frac{4n}{1 + OM^2}.$$

Đẳng thức xảy ra khi và chỉ khi $M \equiv O$.

**Bài toán 6** *(T12/373, THTT).* *Cho tứ diện $ABCD$ có trọng tâm $G$, bán kính mặt cầu ngoại tiếp $R$. Chứng minh rằng*
$$GA + GB + GC + GD + 4R \ge \frac{2}{\sqrt{6}}(AB + AC + AD + BC + CD + DB).$$

**Lời giải.** Trước hết, ta phát biểu các bổ đề sau:

- **Bổ đề 1.** Nếu $G$ là trọng tâm của tứ diện $ABCD$ thì $GA^2 = \dfrac{3(AB^2 + AC^2 + AD^2) - (CD^2 + DB^2 + BC^2)}{16}$.
  *Chứng minh bổ đề 1.* Gọi $G_A$ là trọng tâm của tam giác $BCD$. Ta có:
  $$GA^2 = \frac{9}{16}AG_A^2 = \frac{9}{16}\cdot\frac{1}{9}(\overrightarrow{AB} + \overrightarrow{AC} + \overrightarrow{AD})^2 = \frac{3(\overrightarrow{AB}^2 + \overrightarrow{AC}^2 + \overrightarrow{AD}^2) - (\overrightarrow{AC} - \overrightarrow{AD})^2 - (\overrightarrow{AD} - \overrightarrow{AB})^2 - (\overrightarrow{AB} - \overrightarrow{AC})^2}{16}$$
  $$= \frac{3(AB^2 + AC^2 + AD^2) - (CD^2 + DB^2 + BC^2)}{16}.$$
- **Bổ đề 2.** Nếu $O, G$ theo thứ tự là tâm mặt cầu ngoại tiếp và trọng tâm của tứ diện $ABCD$ thì
  $$R^2 - OG^2 = \frac{GA^2 + GB^2 + GC^2 + GD^2}{4} = \frac{AB^2 + AC^2 + AD^2 + CD^2 + DB^2 + BC^2}{16}.$$
  *Chứng minh bổ đề 2.* Sử dụng định lý 2, ta có: $OA^2 + OB^2 + OC^2 + OD^2 = GA^2 + GB^2 + GC^2 + GD^2 + 4OG^2$ hay $R^2 - OG^2 = \dfrac{GA^2 + GB^2 + GC^2 + GD^2}{4}$. Kết hợp bổ đề 1 ta có điều phải chứng minh.

Trở lại bài toán, sử dụng các bổ đề 1 và 2, ta có đánh giá:
$$R \cdot GA = OA \cdot GA \ge \overrightarrow{OA}\cdot\overrightarrow{GA} = \frac{OA^2 + GA^2 - OG^2}{2} = \frac{GA^2 + R^2 - OG^2}{2} = \frac{AB^2 + AC^2 + AD^2}{8}.$$

Sử dụng bất đẳng thức AM – GM và bất đẳng thức Cauchy – Schwarz, ta nhận được:
$$\sqrt{6}(R + GA) \ge 2\sqrt{6}\sqrt{R \cdot GA} = \sqrt{3}\sqrt{8R \cdot GA} \ge \sqrt{3(AB^2 + AC^2 + AD^2)} \ge AB + AC + AD.$$

Một cách tương tự, ta cũng có: $\sqrt{6}(R + GB) \ge BC + BD + BA$; $\sqrt{6}(R + GC) \ge CD + CA + CB$; $\sqrt{6}(R + GD) \ge DA + DB + DC$.

Từ đó suy ra: $GA + GB + GC + GD + 4R \ge \dfrac{2}{\sqrt{6}}(AB + AC + AD + BC + CD + DB)$. Đẳng thức xảy ra $\Leftrightarrow$ tứ diện $ABCD$ đều.

**Bài toán 7.** *Cho tứ diện $ABCD$ nội tiếp mặt cầu $(O)$, $G$ là trọng tâm tứ diện. Các đường thẳng $AG, BG, CG$ và $DG$ cắt lại $(O)$ theo thứ tự tại $A_1, B_1, C_1, D_1$. Chứng minh rằng:*
a) $GA \cdot GB \cdot GC \cdot GD \le GA_1 \cdot GB_1 \cdot GC_1 \cdot GD_1$;
b) $\dfrac{1}{GA} + \dfrac{1}{GB} + \dfrac{1}{GC} + \dfrac{1}{GD} \ge \dfrac{1}{GA_1} + \dfrac{1}{GB_1} + \dfrac{1}{GC_1} + \dfrac{1}{GD_1}$;
c) $GA_1 + GB_1 + GC_1 + GD_1 \ge GA + GB + GC + GD$.

**Lời giải.** Ta sử dụng kí hiệu $\sum GA = GA + GB + GC + GD$.

a) Ta có bất đẳng thức cần chứng minh tương đương bất đẳng thức: $(GA \cdot GB \cdot GC \cdot GD)^2 \le (GA \cdot GA_1) \cdot (GB \cdot GB_1) \cdot (GC \cdot GC_1) \cdot (GD \cdot GD_1)$. Mặt khác: $GA \cdot GA_1 = GB \cdot GB_1 = GC \cdot GC_1 = GD \cdot GD_1 = R^2 - OG^2$ và sử dụng định lí 2, ta có:
$$4R^2 - 4OG^2 = \sum GA^2 \ge \frac{1}{4}\left(\sum GA\right)^2 \ge \frac{1}{4} \cdot 16\sqrt{GA \cdot GB \cdot GC \cdot GD}$$
hay $(R^2 - OG^2)^4 \ge (GA \cdot GB \cdot GC \cdot GD)^2$. Bất đẳng thức được chứng minh xong.

b) Ta có: $\displaystyle \sum \frac{1}{GA_1} = \sum \frac{GA}{R^2 - OG^2} = \frac{1}{R^2 - OG^2} \sum GA$. Do đó bất đẳng thức cần chứng minh tương đương $(R^2 - OG^2)\sum \dfrac{1}{GA} \ge \sum GA$. Thật vậy, sử dụng bất đẳng thức Cauchy – Schwarz, ta có:
$$(R^2 - OG^2)\sum \frac{1}{GA} = \frac{1}{4}\sum GA^2 \sum \frac{1}{GA} \ge \frac{1}{16}\left(\sum GA\right)^2 \sum \frac{1}{GA} \ge \frac{1}{16}\left(\sum GA\right)^2 \frac{16}{\sum GA} = \sum GA.$$

c) Sử dụng các kết quả trên, ta có: $\displaystyle \sum GA_1 = \sum \frac{GA_1 \cdot GA}{GA} = (R^2 - OG^2)\sum \frac{1}{GA} \ge \sum GA$.

**Bài toán 8** *(Crux Problem 2629).* *Cho tam giác $ABC$, gọi $S$ là điểm đối trung của tam giác. Chứng minh rằng*
$$\frac{1}{3}(SA^2 + SB^2 + SC^2) \ge \frac{BC^2 \cdot SA^2 + CA^2 \cdot SB^2 + AB^2 \cdot SC^2}{BC^2 + CA^2 + AB^2}.$$

**Lời giải.** Trước hết ta nhắc lại kết quả quan trọng sau: $a^2\overrightarrow{SA} + b^2\overrightarrow{SB} + c^2\overrightarrow{SC} = \vec{0}$ hay $S$ là tâm tỉ cự của hệ điểm $\{A, B, C\}$ ứng với hệ số $\{a^2, b^2, c^2\}$. Gọi $G$ là trọng tâm của tam giác $ABC$. Sử dụng định lý 2, ta có các kết quả sau:
$$SA^2 + SB^2 + SC^2 = 3SG^2 + GA^2 + GB^2 + GC^2 \quad \text{và} \quad a^2 GA^2 + b^2 GB^2 + c^2 GC^2 = (a^2 + b^2 + c^2)SG^2 + a^2 SA^2 + b^2 SB^2 + c^2 SC^2.$$

Khi đó, bất đẳng thức cần chứng minh được biểu diễn dưới dạng:
$$6(a^2 + b^2 + c^2)SG^2 \ge (2a^2 - b^2 - c^2)GA^2 + (2b^2 - c^2 - a^2)GB^2 + (2c^2 - a^2 - b^2)GC^2 \quad (*).$$

Mặt khác: $GA^2 = \dfrac{1}{9}(2b^2 + 2c^2 - a^2)$, $GB^2 = \dfrac{1}{9}(2c^2 + 2a^2 - b^2)$, $GC^2 = \dfrac{1}{9}(2a^2 + 2b^2 - c^2)$. Bằng các biến đổi đại số, vế phải của $(*)$ là:
$$-\frac{1}{3}\left[(a^2 - b^2)^2 + (b^2 - c^2)^2 + (c^2 - a^2)^2\right] \le 0.$$

Bất đẳng thức $(*)$ được giải quyết. Đẳng thức xảy ra khi và chỉ khi $S \equiv G$ hay tam giác $ABC$ đều.

## Bài tập tự luyện

1. Cho tam giác $ABC$ có độ dài các cạnh lần lượt là $a, b, c$ và $P$ là một điểm bất kì nằm trong mặt phẳng. Chứng minh rằng $PA^2 + PB^2 + PC^2 \ge \dfrac{a^2 + b^2 + c^2}{3}$.
2. *(T10/244, TH&TT)* Gọi $l$ và $R$ lần lượt là tổng độ dài các cạnh và bán kính mặt cầu ngoại tiếp một tứ diện. Hỏi trong số các tứ diện, tứ diện nào đạt GTLN của tỉ số $\dfrac{l}{R}$? Và tính GTLN đó.
3. *(Problem 3394, Dragoljub Milosevic, G. Milanovac, Serbia, CRUX)* Cho tứ diện $ABCD$. Kí hiệu $h_A$ và $m_A$ lần lượt chỉ độ dài đường cao và độ dài đường trọng tuyến xuất phát từ đỉnh $A$ đến mặt $(BCD)$ đối diện. Gọi $V$ là thể tích của tứ diện. Chứng minh rằng $(h_A + h_B + h_C + h_D)(m_A^2 + m_B^2 + m_C^2 + m_D^2) \ge \dfrac{128}{\sqrt{3}}V$.
4. *(Problem 11433, American Mathematical Monthly)* Cho $n$ là một số nguyên dương và các điểm $A_1, A_2, \dots, A_n,\, B_1, B_2, \dots, B_n,\, C_1, C_2, \dots, C_n$ cùng thuộc mặt cầu $(S)$ có bán kính bằng $1$. Chứng minh rằng tồn tại điểm $P$ thuộc mặt cầu $(S)$ sao cho $\displaystyle \sum_{i = 1}^{n} PA_i^2 = \sum_{i = 1}^{n} PB_i^2 = \sum_{i = 1}^{n} PC_i^2$.
