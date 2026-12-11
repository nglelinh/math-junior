---
layout: thtt_article
title: "Suy nghĩ về mở rộng một bài toán"
slug: "08-suy-nghi-ve-mo-rong-mot-bai-toan"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Lê Quốc Hán (Nghệ An)"
issue: 226
month: "04"
year: 1996
magazine_pages: "16, Bìa 3"
pages: "16, Bìa 3"
lang: vi
permalink: /thtt/226/08-suy-nghi-ve-mo-rong-mot-bai-toan/
---

Cách đây ba mươi năm, tạp chí *Toán học và Tuổi trẻ* từng đăng một bài toán hình học quen thuộc:

### Bài toán 1
Cho tam giác đều $ABC$ cạnh $a$ và một điểm $M$ bất kì trên đường tròn ngoại tiếp tam giác đó. Đặt $MA = x,\; MB = y,\; MC = z$. Chứng minh rằng $x^2 + y^2 + z^2 = 2a^2$.

Lời giải sơ cấp của bài toán này không khó: giả sử $M$ nằm trên cung nhỏ $BC$, theo định lí Ptôlêmê cho tứ giác nội tiếp $ABMC$ ta có $x = y + z$; sau đó áp dụng định lí hàm số côsin cho các tam giác $ABM$ và $ACM$ sẽ suy ra điều phải chứng minh.

Từ Bài toán 1, tác giả từng đề xuất hai bài toán mở rộng sau:

### Bài toán 2
Cho đa giác đều $A_1A_2\dots A_n$ và điểm $M$ chuyển động trên đường tròn ngoại tiếp đa giác đó. Chứng minh rằng tổng $\displaystyle\sum_{i=1}^n MA_i^2$ nhận một giá trị không đổi.

### Bài toán 3
Cho tứ diện đều $ABCD$ cạnh $a$ và điểm $M$ chuyển động trên mặt cầu ngoại tiếp tứ diện đó. Đặt $x = MA,\; y = MB,\; z = MC,\; t = MD$. Chứng minh rằng $x^2 + y^2 + z^2 + t^2 = 3a^2$.

Trong một thời gian dài, cả hai bài toán 2 và 3 đều khó giải theo lối cũ, vì cách giải Bài toán 1 không dễ chuyển sang đa giác đều hay không gian (chẳng hạn bất đẳng thức Ptôlêmê trong không gian cho tứ diện không đạt dấu bằng). Mười lăm năm sau (trong bài *"Trở về quá khứ có gì lợi"*, THTT số 4 năm 1981), một bài toán mở rộng nữa lại được đặt ra:

### Bài toán 4
Nếu $M$ là điểm tùy ý trên đường tròn ngoại tiếp đa giác đều $2m$ cạnh $A_1A_2\dots A_{2m}$ thì:
$$MA_1^2 + MA_3^2 + \dots + MA_{2m-1}^2 = MA_2^2 + MA_4^2 + \dots + MA_{2m}^2.$$

Nhân dịp kỉ niệm 30 năm tạp chí, đọc kĩ lại Bài toán 1, ta nhận ra một điểm mấu chốt: tâm đường tròn ngoại tiếp tam giác đều chính là trọng tâm của tam giác đó. Điều này dẫn tới **công thức Lagrăng** (xem thêm bài *"Khoảng cách giữa các trọng tâm của hai hệ điểm"*, THTT số 3+4 năm 1991):

> Cho $O$ là trọng tâm của hệ điểm $A_1, A_2, \dots, A_m$ và $M$ là một điểm tùy ý trong không gian. Khi đó:
> $$MO^2 = \frac{1}{m}\sum_{i=1}^m MA_i^2 - \frac{1}{m^2}\sum_{1 \le i < j \le m} A_iA_j^2.$$

Nhờ công thức Lagrăng, toàn bộ các Bài toán 1, 2, 3 và 4 đều trở thành những hệ quả trực tiếp và hết sức ngắn gọn! Quá trình đó cho thấy: nhiều bài toán thoạt nhìn phức tạp, nhưng khi tìm ra bản chất chung thì lời giải trở nên đơn giản và giải quyết được cả một lớp bài toán cùng họ.

Không dừng ở đó, giả thiết $M$ chạy trên đường tròn tâm $O$ bán kính $\dfrac{a}{\sqrt{3}}$ còn gợi mở hướng tìm tập hợp điểm:

### Bài toán 5
Cho hệ điểm cố định $A_1, A_2, \dots, A_n$ và các số thực $\lambda_1, \lambda_2, \dots, \lambda_n$ thỏa mãn $\displaystyle\sum_{i=1}^n \lambda_i \ne 0$. Tìm tập hợp các điểm $M$ thỏa mãn:
$$\sum_{i=1}^n \lambda_i MA_i^2 = k^2,$$
trong đó $k$ là độ dài cho trước.

Lời giải bài toán này dựa trên kĩ thuật tâm tỉ cự (tương tự chứng minh công thức Lagrăng bằng tích vô hướng). Xét trường hợp đặc biệt $n = 2$:

### Bài toán 6
Cho hai điểm $A, B$ cố định và hai số thực $\alpha, \beta$ thỏa mãn $\alpha + \beta \ne 0$. Tập hợp các điểm $M$ thỏa mãn $\alpha MA^2 + \beta MB^2 = k^2$ (với $k$ cho trước) là một đường tròn (trong mặt phẳng) hoặc một mặt cầu (trong không gian), có thể suy biến thành một điểm hoặc tập rỗng.

**Chứng minh** *(trong mặt phẳng).* Lấy điểm $I$ cố định sao cho $\alpha\overrightarrow{IA} + \beta\overrightarrow{IB} = \overrightarrow{0}$. Khi đó:
$$k^2 = \alpha MA^2 + \beta MB^2 = \alpha\left(\overrightarrow{MI} + \overrightarrow{IA}\right)^2 + \beta\left(\overrightarrow{MI} + \overrightarrow{IB}\right)^2 = (\alpha + \beta)MI^2 + \alpha IA^2 + \beta IB^2.$$

Vì $\alpha + \beta \ne 0$ nên:
$$MI^2 = \frac{k^2 - (\alpha IA^2 + \beta IB^2)}{\alpha + \beta},$$
suy ra điều phải chứng minh.

---

Trên cơ sở kết quả Bài toán 6 (tâm tỉ cự), ta tiếp tục mở rộng cho tam giác bất kì:

### Bài toán 7
Cho tam giác $ABC$ và điểm $M$ chuyển động trên đường tròn ngoại tiếp tam giác đó. Xác định các hằng số $x, y, z$ để biểu thức $xMA^2 + yMB^2 + zMC^2$ không phụ thuộc vào vị trí điểm $M$.

**Lời giải.** Ta chọn $x = \sin 2A,\; y = \sin 2B,\; z = \sin 2C$; khi đó ta sẽ chứng minh:
$$xMA^2 + yMB^2 + zMC^2 = 4S_{\triangle ABC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/226/figures/fig-08-bai-toan-7.svg' | relative_url }}" alt="Hình vẽ Bài toán 7 — Đường tròn ngoại tiếp (O) của tam giác ABC và điểm M">
  <figcaption>Minh họa Bài toán 7 — Tam giác nhọn ABC nội tiếp đường tròn (O)</figcaption>
</figure>

Để trình bày gọn, ta xét trường hợp $\triangle ABC$ nhọn và giả sử $M$ nằm trên cung nhỏ $BC$. Gọi $A'$ là giao điểm của $AO$ với $BC$, và kẻ $OH \perp BC$.

Vì $OB = OC = R$ (bán kính đường tròn ngoại tiếp $\triangle ABC$) và $\sin\widehat{OA'B} = \sin\widehat{OA'C}$, nên hai tam giác $BOA'$ và $COA'$ có bán kính đường tròn ngoại tiếp bằng nhau. Áp dụng định lí hàm số sin:
$$\frac{BA'}{\sin\widehat{BOA'}} = \frac{A'C}{\sin\widehat{COA'}} \implies \frac{BA'}{A'C} = \frac{\sin\widehat{BOA'}}{\sin\widehat{COA'}} = \frac{\sin 2C}{\sin 2B} = \frac{z}{y} \implies y\overrightarrow{A'B} + z\overrightarrow{A'C} = \overrightarrow{0}.$$

Áp dụng đẳng thức ở Bài toán 6 cho cặp điểm $(B, C)$ với tâm tỉ cự $A'$:
$$yMB^2 + zMC^2 = (y + z)MA'^2 + yA'B^2 + zA'C^2. \tag{1}$$

Mặt khác, trong tam giác vuông $OHA'$ ta có $OH = OA'\cos\widehat{HOA'} = OA'\cos(B - C)$, suy ra:
$$OA' = \frac{OH}{\cos(B - C)} = \frac{R\cos A}{\cos(B - C)} = \frac{OA\cos A}{\cos(B - C)}.$$

Ta lại có:
$$\frac{\sin 2A}{\sin 2B + \sin 2C} = \frac{2\sin A\cos A}{2\sin(B + C)\cos(B - C)} = \frac{\cos A}{\cos(B - C)},$$
suy ra $\dfrac{OA'}{OA} = \dfrac{\sin 2A}{\sin 2B + \sin 2C} = \dfrac{x}{y + z}$, và vì $O$ nằm giữa $A$ và $A'$ nên $(y + z)\overrightarrow{OA'} + x\overrightarrow{OA} = \overrightarrow{0}$.

Áp dụng lại Bài toán 6 cho cặp điểm $(A', A)$ với tâm tỉ cự $O$:
$$(y + z)MA'^2 + xMA^2 = (x + y + z)MO^2 + (y + z)OA'^2 + xOA^2. \tag{2}$$

Cộng vế theo vế (1) và (2):
$$xMA^2 + yMB^2 + zMC^2 = (x + y + z)MO^2 + yA'B^2 + zA'C^2 + (y + z)OA'^2 + xOA^2.$$

Do $MO = R$ không đổi nên vế phải là hằng số không phụ thuộc vào vị trí của $M$ trên $(O)$. Cho $M \equiv A$ để tính hằng số này:
$$yAB^2 + zAC^2 = 4R^2\sin 2B\sin^2 C + 4R^2\sin 2C\sin^2 B = 8R^2\sin A\sin B\sin C = 4S_{\triangle ABC}.$$

*(Ghi chú: kết quả này tương đương với việc chọn $x : y : z = \sin 2A : \sin 2B : \sin 2C$, chính là hệ số của tâm đường tròn ngoại tiếp $O$.)*

**Ba câu hỏi mở dành cho bạn đọc:**
1. Hãy tìm một cách chứng minh ngắn gọn, đẹp hơn cho lời giải Bài toán 7 trên đây.
2. Hãy tìm tất cả các bộ $(x, y, z)$ thỏa mãn yêu cầu của bài toán ở dạng tổng quát nhất.
3. Hãy mở rộng bài toán sang hình học không gian (cho tứ diện nội tiếp mặt cầu).
