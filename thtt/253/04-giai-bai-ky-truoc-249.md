---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/249 – T10/249 và L1/249 – L2/249)"
slug: "04-giai-bai-ky-truoc-249"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 253
month: "07"
year: 1998
magazine_pages: "3–11"
pages: "3–11"
lang: vi
permalink: /thtt/253/04-giai-bai-ky-truoc-249/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/photos/banner-giai-bai-ki-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/249

**Đề bài.** Kí hiệu $p_n$ là số nguyên tố thứ $n$ ($n \ge 2$). Chứng minh rằng:
$$\frac{p_1 + p_2 + \dots + p_n}{n} \le p_n - \frac{n^2 - n - 1}{n}.$$

**Lời giải** *(của Đỗ Trung Tiến, 7C, Hà Nội – Amsterdam, Hà Nội và nhiều bạn).*

Xét hiệu:
$$n p_n - (p_1 + p_2 + \dots + p_n) = (p_n - p_1) + (p_n - p_2) + \dots + (p_n - p_{n-1}).$$

Với $k \ge 2$ ta luôn có $p_{k+1} \ge p_k + 2$ nên:
$$p_n - p_1 = (p_n - p_{n-1}) + (p_{n-1} - p_{n-2}) + \dots + (p_2 - p_1) \ge 2(n - 2) + 1 = 2n - 3.$$

Tương tự ta có:
$$\begin{aligned} p_n - p_2 &\ge 2(n - 2), \\ p_n - p_3 &\ge 2(n - 3), \\ &\vdots \\ p_n - p_{n-1} &\ge 2. \end{aligned}$$

Từ đó suy ra:
$$n p_n - (p_1 + p_2 + \dots + p_n) \ge 2\big[1 + 2 + \dots + (n - 2)\big] + 2n - 3 = n^2 - n - 1$$
$$\Rightarrow p_n - \frac{n^2 - n - 1}{n} \ge \frac{p_1 + p_2 + \dots + p_n}{n} \quad \text{(đpcm)}.$$

Đẳng thức xảy ra khi và chỉ khi $n = 2; 3; 4$. Với $n \ge 5$ thì $p_5 = p_4 + 4 > p_4 + 2$ nên bất đẳng thức không thể trở thành đẳng thức.

**Nhận xét.** Ngoài cách trên, rất nhiều bạn sử dụng phép quy nạp toán học để chứng minh và cho kết luận đúng; tuy nhiên không phải bạn nào cũng chỉ ra đầy đủ các trường hợp đẳng thức xảy ra. Một số bạn có lời giải trình bày tốt: Trương Anh Huy (Khánh Hòa), Ngô Việt Dũng (Quảng Bình), Ngô Trung Hiếu (TP Hồ Chí Minh), Triệu Tuấn Đạt, Phạm Đức Hiệp (Hải Phòng), Đinh Quyết Tiến (Ninh Bình), Lương Ngọc Giáp (Thanh Hóa), Trương Yến Nhi (Bạc Liêu), Nguyễn Nhật Tân (Hà Tĩnh), Trần Việt Anh (Quảng Trị), Hồ Thị Thanh Trang (Đắc Lắc)... *(Lê Thống Nhất)*

## Bài T2/249 *(bản gốc in nhầm T2/259)*

**Đề bài.** Tồn tại bao nhiêu bộ ba các số tự nhiên $x, y, z$ ($x < y < z$) sao cho $xyz = 10000$?

**Lời giải.**

*Cách 1* *(của Phạm Gia Vĩnh Anh, 8CT, PTTH Năng khiếu Trần Phú, Hải Phòng).*

Vì $xyz = 10000 = 2^4 \cdot 5^4$ và $x < y < z$ nên suy ra $x \le 20$. Vậy có:
$$x \in \{1;\; 2;\; 2^2;\; 5;\; 2^3;\; 2\cdot 5;\; 2^4;\; 2^2\cdot 5\}.$$

Ta nhận xét với $x = 1 \Rightarrow 1 < y < 100$ (do $x < y < z$). Như thế:
$$y \in \{2;\; 2^2;\; 5;\; 2^3;\; 2\cdot 5;\; 2^4;\; 2^2\cdot 5;\; 2^3\cdot 5;\; 2\cdot 5^2;\; 2^4\cdot 5;\; 5^2\}.$$
Nghĩa là với $x = 1$ ta có thể có $11$ bộ ba số $x, y, z$ thỏa mãn điều kiện của đầu bài. Một cách tương tự, ta lần lượt xét:

- $x = 2$: tìm được $8$ bộ số $x, y, z$ thỏa mãn.
- $x = 2^2$: tìm được $4$ bộ số $x, y, z$ thỏa mãn.
- $x = 5$: tìm được $6$ bộ số $x, y, z$ thỏa mãn.
- $x = 2^3$: tìm được $2$ bộ số $x, y, z$ thỏa mãn.
- $x = 2\cdot 5$: tìm được $2$ bộ số $x, y, z$ thỏa mãn.
- $x = 2^4$ và $x = 2^2\cdot 5$: không tìm được $y, z$ thỏa mãn.

Tóm lại tồn tại $11 + 8 + 4 + 6 + 2 + 2 = 33$ bộ ba số $x, y, z$ thỏa mãn điều kiện của đầu bài.

*Cách 2* *(của Đinh Quyết Tiến, 7A, THCS thị trấn Yên Ninh A, Yên Khánh, Ninh Bình và Lương Thế Nhân, 9A, chuyên Bạc Liêu).*

Trước hết ta tìm xem có bao nhiêu bộ ba số tự nhiên $(x, y, z)$ thỏa mãn $xyz = 10000$.

Số $10000$ có $25$ ước số, những ước số này có dạng $2^a \cdot 5^b$ ($a, b \in \mathbb{N};\; a, b \le 4$). Do đó số bộ ba số tự nhiên $(x, y, z)$ bằng số bộ hai số tự nhiên $(x, y)$ thỏa mãn $x\cdot y = 2^a \cdot 5^b$ (1) ($a, b \in \mathbb{N};\; a, b \le 4$).

Mà số bộ hai số tự nhiên thỏa mãn (1) là $(1 + 2 + 3 + 4 + 5)^2 = 225$. Nói cách khác là có $225$ bộ ba số tự nhiên $(x, y, z)$ thỏa mãn $xyz = 10000$. Nhưng $10000 = 2^4 \cdot 5^4$ có $9$ ước số là số chính phương, mỗi ước số sẽ cho $3$ bộ ba số tự nhiên $(x, y, z)$ mà có hai số bằng nhau (vì $10000$ không phải là lập phương đúng nên không có bộ nào $x = y = z$). Nên ta còn lại $225 - 27 = 198$ bộ ba số tự nhiên $(x, y, z)$ trong đó $x, y, z$ đôi một khác nhau. $198$ bộ ba số $(x, y, z)$ này là hoán vị của số bộ ba số tự nhiên $(x, y, z)$ mà $x < y < z$.

Vậy tồn tại $198 : 3! = 198 / 6 = 33$ bộ số tự nhiên $x < y < z$ với $xyz = 10000$.

**Nhận xét.** Nhiều bạn ở các tỉnh Bắc Ninh, Phú Thọ, Hà Tây, Hà Nội, Hải Phòng, Nam Định, Thanh Hóa, Nghệ An, Quảng Bình, Thừa Thiên – Huế, Quảng Nam, Quảng Ngãi, Khánh Hòa có lời giải tốt. *(Tố Nguyên)*

## Bài T3/249

**Đề bài.** Tìm hai số nguyên $m, n$ để hệ phương trình ẩn $x$ sau đây có nghiệm nguyên:
$$\begin{cases} 4x^3 + mx^2 + 2x + 2m + 3n = 0 & (1) \\ nx^2 - 2x + 3n = 0 & (2) \end{cases}$$

**Lời giải** *(Dựa theo Trương Minh Trung, 9A trường Chất lượng cao Diễn Châu – Nghệ An).*

Hiển nhiên với $n = 0$ đồng thời $m = 0$ thì ta có nghiệm $x = 0$; còn với $n = 0$ mà $m \ne 0$ thì hệ vô nghiệm. Với $n \ne 0$ thì (2) trở thành phương trình bậc hai và có $\Delta' = 1 - 3n^2 < 0$ (vì $n$ nguyên khác $0$), do đó vô nghiệm, suy ra hệ vô nghiệm. Vậy hệ có nghiệm $x = 0$ khi và chỉ khi $m = 0;\; n = 0$.

Để cho bài toán hấp dẫn hơn, có thể sửa lại một chút như sau: giữ nguyên phương trình (1), còn trong phương trình (2) thì thay $3n$ bằng $-3n$. Khi đó, với $n = 0$ ta cũng giải tương tự như trên, còn với $n \ne 0$ thì (2) có nghiệm $x_1, x_2 \in \mathbb{Z}$ sao cho $x_1 + x_2 = \dfrac{2}{n}$, đồng thời $x_1 x_2 = -3n : n = -3 = 1\cdot(-3) = (-1)\cdot 3$. Như thế thì $x_1 + x_2 = \pm 2$ hay $n = \pm 1$.

- Với $n = 1$ thì (2) có hai nghiệm là $-1$ và $3$; thay vào (1) được $m_1 = 1$ và $m_2 = -\dfrac{117}{11} \notin \mathbb{Z}$ (loại).
- Với $n = -1$ thì (2) có hai nghiệm là $1$ và $-3$; thay vào (1) được $m_3 = -1$ và $m_4 = \dfrac{117}{11} \notin \mathbb{Z}$ (loại).

Vậy:
- với $m = 0, n = 0$ hệ có nghiệm nguyên là $x = 0$;
- với $m = 1, n = 1$ hệ có nghiệm nguyên là $x = -1$;
- với $m = -1, n = -1$ hệ có nghiệm nguyên là $x = 1$.

**Nhận xét.** Có 256 bài giải, tất cả đều giải đúng như phần đầu ở trên. Hoan nghênh bạn Trương Minh Trung có phương pháp tự học tốt, không chỉ giải bài toán mà còn đề xuất các bài toán mới. Các lời giải tốt gồm có: Đỗ Quang Khánh, Hà Anh Tuấn (Quảng Ninh), Đào Duy Bình (Tây Ninh), Nguyễn Ninh Thuận (Đồng Nai), Vũ Bá Toản (Hải Dương). *(Đặng Viễn)*

## Bài T4/249 *(bản gốc in nhầm T4/241)*

**Đề bài.** Cho $\triangle ABC$, $I$ là tâm đường tròn nội tiếp, $d$ là đường thẳng qua $I$, cắt tia $BC$ và các đoạn $CA, AB$ theo thứ tự tại $A_1, B_1, C_1$. Chứng minh rằng:
$$\frac{BC}{IA_1} + \frac{CA}{IB_1} = \frac{AB}{IC_1}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/figures/fig-04-t4-249.svg' | relative_url }}" alt="Hình 1 Bài T4/249: Đường thẳng qua tâm nội tiếp I cắt các cạnh tam giác ABC">
  <figcaption>Hình 1 (Bài T4/249)</figcaption>
</figure>

**Lời giải** *(của Nguyễn Đăng Quý, 9A – THCS Thuận Thành – Bắc Ninh).*

Xét $\triangle AB_1C_1$ với phân giác trong $AI$ của góc $\angle B_1AC_1$ (h.1). Ta có:
$$\frac{AB_1}{IB_1} = \frac{AC_1}{IC_1}. \tag{1}$$

Xét $\triangle BC_1A_1$ với phân giác trong $BI$ của góc $\angle C_1BA_1$. Ta có:
$$\frac{BA_1}{IA_1} = \frac{BC_1}{IC_1}. \tag{2}$$

Xét $\triangle CA_1B_1$ với phân giác ngoài $CI$ của góc $\angle A_1CB_1$. Ta có:
$$\frac{CB_1}{IB_1} = \frac{CA_1}{IA_1} \Rightarrow \frac{CB_1}{IB_1} - \frac{CA_1}{IA_1} = 0. \tag{3}$$

Từ (1), (2), (3) suy ra:
$$\frac{AB_1 + CB_1}{IB_1} + \frac{BA_1 - CA_1}{IA_1} = \frac{AC_1 + BC_1}{IC_1}$$
$$\Rightarrow \frac{AC}{IB_1} + \frac{BC}{IA_1} = \frac{AB}{IC_1} \quad \text{(đpcm)}.$$

**Nhận xét.**
1. Có khoảng 180 bạn giải bài này. Đa số giải theo hướng trên; một số bạn sử dụng diện tích hoặc tam giác đồng dạng cũng cho lời giải đúng nhưng hơi dài.
2. Bạn Đào Công Trực (9B, THCS Chu Văn An, Thanh Hà, Hải Dương) nhận xét: nếu $d$ là đường thẳng bất kì qua $I$ thì một trong ba số $\dfrac{BC}{IA_1}, \dfrac{CA}{IB_1}, \dfrac{AB}{IC_1}$ bằng tổng hai số còn lại.
3. Các bạn Phan Vũ Toàn, Lê Hoài Anh (8A, Lê Quý Đôn, Cầu Giấy, Hà Nội) còn có nhận xét tổng quát hơn: cho $\triangle ABC$, $M$ là điểm bất kì trong tam giác, $d$ là đường thẳng bất kì qua $M$ cắt các đường thẳng $BC, CA, AB$ tại $A_1, B_1, C_1$; khi đó một trong ba số $\dfrac{S(MBC)}{MA_1}, \dfrac{S(MCA)}{MB_1}, \dfrac{S(MAB)}{MC_1}$ bằng tổng hai số còn lại.
4. Nhiều bạn có lời giải tốt ở Thanh Hóa, Nghệ An, Hải Dương, Quảng Bình, Hà Nam, Hà Nội, Hà Tây, Hải Phòng, TP. Hồ Chí Minh. *(Nguyễn Minh Hà)*

## Bài T5/249 *(bản gốc in nhầm T5/248)*

**Đề bài.** Trên các cạnh $BC, CD$ của hình vuông đơn vị $ABCD$ ta lấy các điểm $M, N$ tương ứng sao cho $MC + CN + NM = 2$. Đường chéo $BD$ cắt các đoạn $AM, AN$ lần lượt tại các điểm $P$ và $Q$. Chứng minh rằng các đoạn thẳng $BP, PQ, QD$ lập thành $3$ cạnh của một tam giác vuông.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/figures/fig-04-t5-249.svg' | relative_url }}" alt="Hình vẽ Bài T5/249: Hình vuông ABCD với đường chéo BD và tam giác vuông QHP">
  <figcaption>Hình vẽ Bài T5/249</figcaption>
</figure>

**Lời giải.**

Trên cạnh $DC$ kéo dài về phía $D$ lấy điểm $K$ sao cho $DK = BM$. Ta có:
$$MN = BM + DN \quad \text{(do giả thiết)} = DK + DN = KN. \tag{1}$$

Mặt khác $\triangle ADK = \triangle ABM \Rightarrow AM = AK$. \tag{2}

Từ (1) và (2) suy ra $\triangle KAN = \triangle MAN$. Từ đó $\angle AKN = \angle AMN = \angle AMB$, $\angle ANK = \angle ANM$. Hạ $AH \perp MN$. Dễ thấy $\triangle AHM = \triangle ABM \Rightarrow HM = BM$, $AH = AB$. Suy ra $AM$ là trung trực của $HB$. Từ đó $PH = PB$ và $\triangle APH = \triangle APB$, $\angle AHP = 45^\circ$.

Chứng minh tương tự $QH = QD$, $\angle AHQ = 45^\circ$.

Vậy $\angle QHP = 90^\circ \Rightarrow QP^2 = HQ^2 + HP^2 = DQ^2 + PB^2$ (đpcm).

**Nhận xét.**
1. Đề nghị các bạn xem thêm lời giải của bài T4/212 (tác giả: Nguyễn Lê Dũng) đăng trên số báo 216 (1995).
2. Bạn Đỗ Trung Tiến và các bạn lớp 7C Hà Nội – Amsterdam, Trần Quang Vinh (Nam Định) và một số bạn khác phát hiện ra sự tương tự của hai bài toán T4/212 và T5/249.
3. Đông đảo bạn đọc ở Quảng Ninh, Thái Nguyên, Yên Bái, Bắc Giang, Bắc Ninh, Vĩnh Phúc, Hà Tây, Hải Dương, Hưng Yên, Hải Phòng, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế, Quảng Ngãi, Đắc Lắc, Đồng Nai, Cà Mau giải tốt bài này. *(Vũ Kim Thủy)*

## Bài T6/249

**Đề bài.** Giải và biện luận phương trình:
$$\operatorname{arctg} \frac{2x}{1 - x^2} = m\sqrt{1 - x^2} + 2\operatorname{arctg} x.$$

**Lời giải.**

*Cách 1* *(của bạn Nguyễn Đức Thọ, $11A_1$, thị xã Lào Cai).*

Điều kiện $1 - x^2 > 0 \iff -1 < x < 1$. Vậy ta đặt $x = \operatorname{tg}\varphi$ với $-\dfrac{\pi}{4} < \varphi < \dfrac{\pi}{4}$.

Khi đó $\operatorname{tg} 2\varphi = \dfrac{2\operatorname{tg}\varphi}{1 - \operatorname{tg}^2\varphi} = \dfrac{2x}{1 - x^2}$, suy ra:
$$\operatorname{arctg} \frac{2x}{1 - x^2} - 2\operatorname{arctg} x = \operatorname{arctg}(\operatorname{tg} 2\varphi) - 2\operatorname{arctg}(\operatorname{tg}\varphi) = 2\varphi - 2\varphi = 0 \quad \left(\text{vì } 2\varphi \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)\right).$$

Vậy nếu $m = 0$ phương trình có nghiệm là mọi $x \in (-1, 1)$. Nếu $m \ne 0$ phương trình vô nghiệm.

*Cách 2* *(của bạn Nguyễn Thế Việt Hưng, $12A_1$, Gia Định).*

Xét hàm số $f(x) = \operatorname{arctg}\dfrac{2x}{1 - x^2} - 2\operatorname{arctg} x$ với $-1 < x < 1$. Ta thấy:
$$f'(x) = \frac{2}{x^2 + 1} - \frac{2}{1 + x^2} = 0.$$

Vậy $f(x)$ là hằng số, do đó $f(x) = f(0) = 0$ với mọi $x \in (-1, 1)$. Từ đó cũng dẫn đến kết luận.

**Nhận xét.** Đây là một bài toán tương đối dễ, có rất nhiều bạn tham gia giải và các lời giải đều đúng. *(Đặng Hùng Thắng)*

## Bài T7/249

**Đề bài.** Cho số nguyên $m \ge 2$ và cho $n \in \mathbb{N}^*$. Chứng minh rằng:
$$\int_0^{1/n} \left(\sum_{k=1}^n (\cos x)^{km} + n\sin x\right) dx < \frac{5}{4}.$$

**Lời giải** *(của đa số các bạn).*

Theo giả thiết ($m \ge 2, n \in \mathbb{N}^*$) ta có:
$$(\cos x)^{km} \le \cos^2 x = 1 - \sin^2 x, \quad \forall x \in \left[0, \frac{1}{n}\right]. \tag{1}$$
Dấu "$=$" xảy ra $\iff x = 0$.

Mặt khác:
$$1 - \sin^2 x + \sin x = \frac{5}{4} - \left(\sin x - \frac{1}{2}\right)^2 \le \frac{5}{4}, \quad \forall x \in \left[0, \frac{1}{n}\right]. \tag{2}$$
Dấu "$=$" xảy ra $\iff \sin x = \dfrac{1}{2}$.

Từ (1) và (2) suy ra $(\cos x)^{km} + \sin x < \dfrac{5}{4}$. Do đó:
$$\sum_{k=1}^n (\cos x)^{km} + n\sin x < \frac{5}{4}n.$$

Suy ra:
$$\int_0^{1/n} \left(\sum_{k=1}^n (\cos x)^{km} + n\sin x\right) dx < \int_0^{1/n} \frac{5}{4}n\,dx = \frac{5}{4} \quad \text{(đpcm)}.$$

**Nhận xét.** Nhiều bạn ở Hà Nội, Thái Nguyên, Hà Tây, Nghệ An, Hải Dương, Thanh Hóa, Thái Bình, Vĩnh Phúc, Nam Định, Hưng Yên, TP Hồ Chí Minh, Đà Nẵng, Bà Rịa – Vũng Tàu, Quảng Ngãi, Vĩnh Long, Quảng Bình có lời giải đúng. *(Nguyễn Văn Mậu)*

## Bài T8/249

**Đề bài.** Cho số nguyên $n \ge 8$ và cho một $n$-giác lồi. Giả sử có thể phân chia $n$-giác lồi đó thành các bát giác lồi sao cho mỗi cạnh của $n$-giác lồi là cạnh của một bát giác lồi. Chứng minh rằng tồn tại $5$ đỉnh liên tiếp của $n$-giác lồi là $5$ đỉnh của cùng một bát giác lồi trong phân chia nói trên.

**Lời giải.**

Gọi $k$ là số bát giác lồi của phân chia nêu trong đề bài. Gọi mỗi góc, mỗi đỉnh của một bát giác lồi tương ứng là một *góc phân chia*, một *điểm phân chia*. Hiển nhiên mỗi đỉnh của $n$-giác lồi là một điểm phân chia. Kí hiệu:

- $A_1$ là tập gồm tất cả các đỉnh của $n$-giác lồi.
- $A_2$ là tập gồm tất cả các điểm phân chia nằm trong $n$-giác lồi và đồng thời nằm trên cạnh (không trùng với các đầu mút) của một bát giác lồi.
- $A_3$ là tập gồm tất cả các điểm phân chia còn lại.

Với mỗi $i = 1, 2, 3$, gọi $t_i$ là số góc phân chia có đỉnh thuộc tập $A_i$ và gọi $\alpha_i$ là trung bình cộng của $t_i$ góc đó. Gọi $\alpha$ là trung bình cộng của tất cả các góc phân chia. Thế thì:
$$\alpha \cdot 8k = t_1 \alpha_1 + t_2 \alpha_2 + t_3 \alpha_3 \le (t_1 + t_2 + t_3)\max\{\alpha_1, \alpha_2, \alpha_3\} = 8k \max\{\alpha_1, \alpha_2, \alpha_3\}$$
$$\Rightarrow \alpha \le \max\{\alpha_1, \alpha_2, \alpha_3\}.$$

Mặt khác, $\alpha = \dfrac{6\pi k}{8k} = \dfrac{3\pi}{4}$. Suy ra:
$$\max\{\alpha_1, \alpha_2, \alpha_3\} \ge \frac{3\pi}{4}. \tag{1}$$

- Xét $\alpha_2$. Nếu $A_2 = \varnothing$ thì $\alpha_2 = 0$. Nếu $A_2 \ne \varnothing$ thì mỗi điểm thuộc $A_2$ sẽ là đỉnh chung của ít nhất $2$ góc phân chia và tổng số đo của các góc này bằng $\pi$. Do đó:
$$\alpha_2 = \frac{\pi \cdot |A_2|}{t_2} \le \frac{\pi \cdot |A_2|}{2|A_2|} = \frac{\pi}{2} < \frac{3\pi}{4}. \tag{2}$$

- Xét $\alpha_3$. Nếu $A_3 = \varnothing$ thì $\alpha_3 = 0$. Nếu $A_3 \ne \varnothing$ thì mỗi điểm thuộc $A_3$ sẽ là đỉnh chung của ít nhất $3$ góc phân chia và tổng số đo của các góc này bằng $2\pi$. Dẫn tới:
$$\alpha_3 = \frac{2\pi \cdot |A_3|}{t_3} \le \frac{2\pi \cdot |A_3|}{3|A_3|} = \frac{2\pi}{3} < \frac{3\pi}{4}. \tag{3}$$

Từ (1), (2), (3) ta được:
$$\alpha_1 \ge \frac{3\pi}{4}. \tag{4}$$

Giả sử không có $5$ đỉnh liên tiếp nào của $n$-giác lồi là $5$ đỉnh của cùng một bát giác lồi. Khi đó, dễ thấy trong $3$ đỉnh liên tiếp của $n$-giác lồi phải có ít nhất một đỉnh là đỉnh chung của ít nhất $2$ góc phân chia. Suy ra trong $n$ đỉnh thuộc $A_1$ phải có ít nhất $\dfrac{n}{3}$ đỉnh mà mỗi đỉnh là đỉnh chung của ít nhất $2$ góc phân chia. Vì thế:
$$t_1 \ge \left(n - \frac{n}{3}\right) + 2\cdot\frac{n}{3} = \frac{4n}{3}.$$

Do vậy:
$$\alpha_1 = \frac{(n - 2)\pi}{t_1} \le \frac{3\pi(n - 2)}{4n} < \frac{3\pi}{4}. \tag{5}$$

Hiển nhiên (5) mâu thuẫn với (4) và mâu thuẫn này cho ta điều phải chứng minh.

**Nhận xét.** Số bạn gửi lời giải không nhiều; một số bạn cho lời giải không đúng do cho rằng $A_2 = \varnothing$. Các bạn có lời giải đúng và hoàn chỉnh: Hoàng Thanh Lâm (Long Xuyên), Trần Quang Vinh (Bạc Liêu), Tạ Xuân Hưng (Yên Bái), Lê Quang Nẫm (TP Hồ Chí Minh) và Hoàng Tùng (ĐHKHTN – ĐHQG Hà Nội). *(Nguyễn Khắc Minh)*

## Bài T9/249

**Đề bài.** Mệnh đề *"giao điểm hai đường phân giác trong của góc tạo bởi hai cặp cạnh đối diện kéo dài của một tứ giác lồi nằm trên đường thẳng nối trung điểm của hai đường chéo"* (nếu một cặp cạnh đối diện nào đó song song với nhau thì coi đường trung bình của chúng là đường phân giác trong) đúng trong trường hợp nào:

1. Hình thang
2. Tứ giác ngoại tiếp
3. Tứ giác nội tiếp
4. Tứ giác lồi bất kì.

**Lời giải** *(của bạn Vũ Đức Nghĩa, 9B, THCS Đông Cương, Thanh Hóa).*

- **Mệnh đề 1** đúng (hiển nhiên).

- **Mệnh đề 2** đúng. Chứng minh (h.1):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/figures/fig-04-t9-249-h1.svg' | relative_url }}" alt="Hình 1 Bài T9/249: Tứ giác ABCD ngoại tiếp đường tròn (I, r)">
  <figcaption>Hình 1 (Bài T9/249 — Mệnh đề 2)</figcaption>
</figure>

Giả sử tứ giác $ABCD$ ngoại tiếp đường tròn $(I, r)$. $M, N$ là trung điểm của các đường chéo $AC, BD$. Ta cần chứng minh $M, N, I$ thẳng hàng. Dễ thấy:
$$\begin{cases} S(MAB) + S(MCD) = \dfrac{1}{2} S(ABCD) & (1) \\ S(NAB) + S(NCD) = \dfrac{1}{2} S(ABCD) & (2) \end{cases}$$

Mặt khác, vì $AB + CD = AD + BC$ nên:
$$\begin{aligned} S(IAB) + S(ICD) &= \frac{1}{2} AB\cdot r + \frac{1}{2} CD\cdot r \\ &= \frac{1}{2}\left(\frac{1}{2}AB\cdot r + \frac{1}{2}CD\cdot r + \frac{1}{2}AD\cdot r + \frac{1}{2}BC\cdot r\right) \\ &= \frac{1}{2}\big(S(IAB) + S(ICD) + S(IAD) + S(IBC)\big) = \frac{1}{2} S(ABCD). \tag{3} \end{aligned}$$

Từ (1), (2), (3) suy ra $M, N, I$ thẳng hàng (đpcm).

- **Mệnh đề 3** đúng. Chứng minh (h.2):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/figures/fig-04-t9-249-h2.svg' | relative_url }}" alt="Hình 2 Bài T9/249: Tứ giác ABCD nội tiếp đường tròn (O)">
  <figcaption>Hình 2 (Bài T9/249 — Mệnh đề 3)</figcaption>
</figure>

Giả sử tứ giác $ABCD$ nội tiếp đường tròn $(O)$. $M, N$ là trung điểm của $AC, BD$. $E = AB \cap CD$; $F = AD \cap BC$. Phân giác của góc $\angle BED$ cắt $MN$ tại $I$. Dễ thấy:
$$\triangle EAC \sim \triangle EDB \Rightarrow \triangle EMC \sim \triangle ENB \Rightarrow \angle MEC = \angle NEB \Rightarrow \angle MEI = \angle NEI \Rightarrow \frac{IM}{IN} = \frac{EM}{EN}.$$

Vì $\triangle EMC \sim \triangle ENB$ nên $\dfrac{EM}{EN} = \dfrac{MC}{NB} = \dfrac{AC}{BD}$. Vậy $\dfrac{IM}{IN} = \dfrac{AC}{BD}$.

Tương tự như vậy ta sẽ chứng minh được phân giác của góc $\angle BFD$ cũng đi qua chính điểm $I$ (đpcm).

- **Mệnh đề 4** không đúng. Ta chỉ ra phản ví dụ sau (h.3):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/figures/fig-04-t9-249-h3.svg' | relative_url }}" alt="Hình 3 Bài T9/249: Phản ví dụ với tam giác ABC và hai trung tuyến BE, CF">
  <figcaption>Hình 3 (Bài T9/249 — Mệnh đề 4)</figcaption>
</figure>

Xét $\triangle ABC$ thỏa mãn điều kiện:
$$\begin{cases} b^2 + c^2 - 2a^2 \ne 0 \\ b \ne c. \end{cases}$$

Các trung tuyến $BE, CF$ cắt nhau tại $G$. Xét tứ giác $BGCE$ (hoặc $AEGF$), nếu mệnh đề 4 đúng thì phân giác của các góc $\angle ABG$ và $\angle ACG$ cắt nhau tại điểm $I$ thuộc đoạn $AG$. Theo tính chất đường phân giác ta có:
$$\frac{BA}{BG} = \frac{CA}{CG} \Rightarrow \frac{BA^2}{BG^2} = \frac{CA^2}{CG^2}$$
$$\Rightarrow \frac{c^2}{2(a^2 + c^2) - b^2} = \frac{b^2}{2(a^2 + b^2) - c^2} \Rightarrow \frac{c^2}{2a^2 - b^2} = \frac{b^2}{2a^2 - c^2}$$
$$\Rightarrow 2a^2 c^2 - c^4 = 2a^2 b^2 - b^4 \Rightarrow b^4 - c^4 = 2a^2(b^2 - c^2) \Rightarrow (b^2 - c^2)(b^2 + c^2 - 2a^2) = 0 \quad \text{(mâu thuẫn)}.$$

**Nhận xét.** Chỉ có 35 bạn tham gia giải và 17 bạn giải đúng. Đáng chú ý là hai bạn Đào Thị Mỹ Châu (Quảng Trị) và Phan Hoàng Hà (Vĩnh Phúc) đã tìm được điều kiện cần và đủ để mệnh đề đúng: tứ giác $ABCD$ thỏa mãn điều kiện đề bài khi và chỉ khi $(h_1 - h_2)(\cot A + \cot B + \cot C + \cot D) = 0$, với $h_1$ là khoảng cách từ $I$ tới $AB, CD$ và $h_2$ là khoảng cách từ $I$ tới $AD, BC$. *(Nguyễn Minh Hà)*

## Bài T10/249

**Đề bài.** Gọi $r$ và $R$ lần lượt là bán kính các mặt cầu nội tiếp, ngoại tiếp tứ diện $A_1 A_2 A_3 A_4$. Giả sử $(O_i, \rho)$ ($i = 1, 2, 3, 4$) là bốn mặt cầu bằng nhau, cùng đi qua một điểm $O'$ và cùng nằm trong tứ diện sao cho mặt cầu $(O_i)$ tiếp xúc với ba mặt của góc tam diện đỉnh $A_i$ của tứ diện $A_1 A_2 A_3 A_4$. Tính $\rho$ theo $R$ và $r$, từ đó suy ra cách dựng bốn mặt cầu nói trên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/figures/fig-04-t10-249.svg' | relative_url }}" alt="Hình vẽ Bài T10/249: Tứ diện A1A2A3A4 với các tâm O, I, O1">
  <figcaption>Hình vẽ Bài T10/249</figcaption>
</figure>

**Lời giải.**

Gọi $I, O$ lần lượt là tâm các mặt cầu nội tiếp và ngoại tiếp tứ diện $A_1 A_2 A_3 A_4$. Vì $(O_1)$ tiếp xúc với các mặt của góc tam diện đỉnh $A_1$ nên $A_1, O_1, I$ thẳng hàng. Do đó khi hạ $O_1M, IN$ cùng vuông góc với $(A_1 A_2 A_3)$ với $M, N \in (A_1 A_2 A_3)$, ta có $A_1, M, N$ thẳng hàng; hơn nữa $O_1M \parallel IN$ (do cùng $\perp (A_1 A_2 A_3)$) nên $\triangle A_1 O_1 M \sim \triangle A_1 I N$. Suy ra $\dfrac{A_1 O_1}{A_1 I} = \dfrac{O_1 M}{IN} = \dfrac{\rho}{r}$. Tương tự:
$$\frac{A_i O_i}{A_i I} = \frac{\rho}{r} \quad \text{với } i = 1, 2, 3, 4.$$

Đặt $h = \dfrac{r}{r - \rho}$, xét phép vị tự $V_I^h : O_i \mapsto A_i$. Mà $O'$ là tâm mặt cầu qua $O_1, O_2, O_3, O_4$ (bán kính $\rho$) nên ảnh của nó qua $V_I^h$ là tâm mặt cầu qua $A_1, A_2, A_3, A_4$, tức là $O$.

Suy ra $\dfrac{R}{\rho} = h = \dfrac{r}{r - \rho}$, hay $Rr = \rho(R + r)$. Vậy:
$$\rho = \frac{Rr}{R + r}.$$

**Cách dựng:** Dựng trên đoạn thẳng $OI$ điểm $O'$ sao cho $IO' = IO \cdot \dfrac{r - \rho}{r}$ *(lưu ý bản in gốc viết $r:(r-\rho)$, thực tế $V_I^h(O') = O$ nên $IO = \dfrac{r}{r-\rho} IO' \Rightarrow IO' = \dfrac{r-\rho}{r} IO = \dfrac{r}{R+r} IO$)* với $\rho = \dfrac{Rr}{R + r}$. Sau đó trong mặt phẳng $(IOA_i)$ kẻ $O'O_i \parallel OA_i$ cắt $IA_i$ tại $O_i$ cần tìm rồi dựng các mặt cầu $(O_i, \rho)$.

**Nhận xét.** Có 43 bài giải, tất cả đều giải đúng. Các lời giải tốt gồm có: Nguyễn Thu Loan (Thái Bình), Bùi Thu Thái (Hải Dương), Trần Xuân Thọ (Sơn La), Trần Chí Hòa (Quảng Bình), Vũ Hoàng Hiệp (Hải Phòng). *(Đặng Viễn)*

## Bài L1/249

**Đề bài.** Hình vẽ bên là một khối thủy tinh hình trụ $MM'N'N$, có một đầu $M'N'$ phẳng, còn đầu kia có dạng bán cầu với bán kính $CM = CO = 6\text{ cm}$. Toàn bộ mặt ngoài được bôi đen, chỉ để hở $2$ lỗ nhỏ ở hai đầu trên trục $OO'$. Có một điểm sáng $S$ trên trục, cách $O$ một khoảng $d = OS = 10\text{ cm}$. Biết chiết suất thủy tinh là $n = 1{,}5$, hãy tính độ dài $OO'$ sao cho $2$ ảnh của $S$ khi đặt mắt tại $O$ và khi đặt mắt tại $O'$ ở cùng một vị trí $S'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/figures/fig-04-l1-249.svg' | relative_url }}" alt="Hình vẽ Bài L1/249: Khối thủy tinh hình trụ có một đầu bán cầu">
  <figcaption>Hình vẽ Bài L1/249</figcaption>
</figure>

**Hướng dẫn giải.**

Khi đặt mắt tại $O'$, ảnh của $S$ là ảnh tạo bởi mặt lưỡng chất phẳng. Khi đặt mắt tại $O$, để tìm ảnh $S'$ của $S$ có thể dùng nhiều cách: xét chùm tia hẹp phát ra từ $S$ tới $O$; coi $S'$ là ảnh tạo bởi quang hệ gồm bản mặt song song dày $10\text{ cm}$ ghép sát một thấu kính mỏng có quang tâm tại $O$ và tiêu cự $f = \dfrac{R}{n - 1} = 12\text{ cm}$; hoặc coi $S'$ là ảnh qua lưỡng chất cầu.

Nếu coi $S'$ là ảnh qua lưỡng chất cầu ta có:
$$\frac{n'}{d'_1} - \frac{n}{d_1} = \frac{n' - n}{R},$$
với $n' = 1;\; n = 1{,}5;\; d_1 = \overline{OS} = -10\text{ cm},\; R = \overline{OC} = -6\text{ cm}$ (chiều dương là chiều truyền ánh sáng). Suy ra $d'_1 = -15\text{ cm}$.

Khi đặt mắt ở $O'$, ảnh $S''$ của $S$ là ảnh tạo bởi lưỡng chất phẳng. Để cho ảnh $S''$ ở cùng vị trí với $S'$ thì ta phải có:
$$SS'' = SO'\left(1 - \frac{1}{n}\right) = d_1 - d'_1.$$

Thay số suy ra $SO' = 15\text{ cm}$. Vậy $OO' = SO + SO' = 25\text{ cm}$.

**Nhận xét.** Các bạn có lời giải đúng và gọn: Nguyễn Hồng Kiên (Hà Nội), Trương Quang Tri (Quảng Ngãi), Vũ Thành Mạnh (Thái Bình), Nguyễn Anh Phúc Đức (Nghệ An), Đỗ Nguyễn Nam Quân (Đà Nẵng), Lê Thanh Bình (Ninh Bình), Đỗ Văn Bảo (Vĩnh Phúc), Nguyễn Thành Nam (Vĩnh Long), Nguyễn Trung Dũng (Nam Định), Dương Nguyên Thành (Bắc Giang), Trần Văn Chí (Bình Định), Nguyễn Ngọc Tuấn (Phú Thọ), Nguyễn Anh Tuấn (Long An). *(Mai Anh)*

## Bài L2/249

**Đề bài.** Một mạch điện được mắc như hình vẽ. Mỗi pin có suất điện động $e = 1{,}5\text{ V}$ và điện trở trong $r = 0{,}5\,\Omega$; $R_1 = 3\,\Omega;\; R_2 = R_3 = R_4 = 2\,\Omega;\; C_1 = C_2 = C_3 = 3 \cdot 10^{-6}\text{ F}$. Tìm điện tích trên mỗi tụ điện khi $K$ mở và khi $K$ đóng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/figures/fig-04-l2-249.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/249">
  <figcaption>Sơ đồ mạch điện Bài L2/249</figcaption>
</figure>

**Hướng dẫn giải.**

**Khi $K$ mở:** dòng điện chỉ qua $R_1$, $I = I_1 = 0{,}75\text{ A}$; $U_{AG} = U_{GD} = 0$. Sơ đồ mắc tụ $C_1$ nối tiếp $(C_2 \parallel C_3)$ và bộ tụ mắc song song với $R_1$:
$$C_{23} = 6 \cdot 10^{-6}\text{ F}; \qquad C_{123} = 2 \cdot 10^{-6}\text{ F}; \qquad U_{R_1} = U_{AB} = 2{,}25\text{ V}$$
$$\Rightarrow q_{123} = q_1 = C_{123} U_{AB} = 4{,}5 \cdot 10^{-6}\text{ C}; \qquad q_2 = q_3 = \frac{q_1}{2} = 2{,}25 \cdot 10^{-6}\text{ C}.$$

**Khi $K$ đóng:** sơ đồ mắc điện trở: $R_1 \parallel (R_2\text{ nt } R_3\text{ nt } R_4) \Rightarrow R_n = 2\,\Omega \Rightarrow I' = 1\text{ A} \Rightarrow I'_1 = \dfrac{2}{3}\text{ A}$ và $I'_2 = I'_3 = I'_4 = \dfrac{1}{3}\text{ A} \Rightarrow U'_{AB} = 2\text{ V}$ và $U'_{AG} = U'_{GD} = U'_{DB} = \dfrac{2}{3}\text{ V}$.

Giả sử khi $K$ đóng, dấu của điện tích trên các bản tụ vẫn như khi $K$ mở (xem hình vẽ). Ta có:
$$\begin{aligned} q'_1 + (q'_2 + q'_3) = 0 &\Rightarrow U'_{C_1} - (U'_{C_2} + U'_{C_3}) = 0, & (1) \\ U'_{DB} = U'_{R_4} = U'_{C_2} + U'_{C_1} &= \frac{2}{3}\text{ V}, & (2) \\ U'_{GB} = U'_{C_3} + U'_{C_1} &\Rightarrow U'_{C_3} + U'_{C_1} = \frac{4}{3}\text{ V}. & (3) \end{aligned}$$

Từ (1), (2), (3) và biết $q = CU$, suy ra $q'_1 = q'_3 = 2 \cdot 10^{-6}\text{ C};\; q'_2 = 0$. Dấu của điện tích trên các bản đúng như đã giả thiết.

**Nhận xét.** Các bạn có lời giải đúng và gọn: Nguyễn Trung Dũng, Nguyễn Hữu Quân (Nam Định), Hoàng Anh Vũ (Quảng Nam), Phan Ngọc Tuấn (Đồng Nai), Nguyễn Văn Thản (Đắc Lắc), Nguyễn Công Chức (Quảng Bình), Nguyễn Tuấn Anh, Phạm Văn Tập, Lê Văn Mạnh (Hải Phòng), Trương Quang Tri (Quảng Ngãi), Trần Thế Hiệp (Vĩnh Long), Hà Mạnh Hùng (Vĩnh Phúc), Lê Thanh Bình (Ninh Bình), Vũ Xuân, Lê Huyền Đức (Bà Rịa – Vũng Tàu). *(Mai Anh)*
