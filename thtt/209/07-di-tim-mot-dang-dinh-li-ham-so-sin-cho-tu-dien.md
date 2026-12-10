---
layout: thtt_article
title: "Đi tìm một dạng định lí hàm số sin cho tứ diện"
slug: "07-di-tim-mot-dang-dinh-li-ham-so-sin-cho-tu-dien"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Trịnh Bằng Giang"
issue: 209
month: 11
year: 1994
magazine_pages: "16–17"
lang: vi
permalink: /thtt/209/07-di-tim-mot-dang-dinh-li-ham-so-sin-cho-tu-dien/
---

Trong đề thi toán tuyển sinh vào đại học Y Dược các tỉnh phía Nam năm 1993 có bài toán: *Chứng minh một tứ diện là gần đều nếu diện tích các mặt của nó là bằng nhau.*

Lời giải dưới đây rất quen thuộc:

Gọi $C', D'$ là hình chiếu vuông góc của $C, D$ xuống đường thẳng $AB$. Chọn $M, N, E$ lần lượt là điểm giữa của $C'D'$, $CD$, $C'D$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/209/figures/fig-07-h1.svg' | relative_url }}" alt="Hình chiếu C', D' của C, D lên AB và mặt phẳng MNE vuông góc AB">
  <figcaption>Hình 1</figcaption>
</figure>

Dễ thấy $\text{mp}(MNE) \parallel DD'$ và $\text{mp}(MNE) \parallel CC' \Rightarrow \text{mp}(MNE) \perp AB \Rightarrow MN \perp AB$, mà $\triangle MDD' = \triangle MCC' \Rightarrow MD = MC \Rightarrow MN \perp DC$. Vậy đoạn vuông góc chung $MN$ của $AB$ và $CD$ đi qua điểm giữa $N$ của $DC$. Bằng cách chiếu $A, B$ xuống đường thẳng $DC$ ta cũng có $MN$ phải đi qua điểm giữa của $AB$. Tóm lại, đoạn nối các trung điểm của $AB$ và $CD$ cũng là đoạn vuông góc chung của chúng $\Rightarrow CA = DB$ và $CB = DA$. Làm tương tự thì có thêm $BA = DC$.

### Đặt vấn đề và tìm kiếm lời giải đại số

**Nhận xét:** Ở trên là lời giải thuần túy hình học trong khi giả thiết của ta:

$$S_{ABC} = S_{BCD} = S_{CDA} = S_{DAB} = S \qquad (1)$$

là một đẳng thức đại số (lượng giác). Vậy liệu có thể tìm được một lời giải đại số cho bài toán này hay không? Để giảm nhẹ khó khăn ta trở về quá khứ và thấy rằng trong tam giác đã có $2$ định lí lượng giác quan trọng: định lí hàm cosin và định lí hàm sin thiết lập mối liên hệ chặt chẽ giữa góc và cạnh. Quay lại tứ diện: từ giả thiết $(1)$ dùng định lí hình chiếu thì có:

$$\begin{aligned}
S &= S\cos(AB) + S\cos(BC) + S\cos(CA) = S\cos(BC) + S\cos(CD) + S\cos(DB) \\
&= S\cos(DC) + S\cos(DA) + S\cos(AC) = S\cos(DA) + S\cos(AB) + S\cos(DB)
\end{aligned}$$

$$\Rightarrow \cos(AB) = \cos(CD); \quad \cos(AC) = \cos(BD); \quad \cos(AD) = \cos(BC)$$

(quy ước: $\cos(AB)$ đọc là cosin của góc nhị diện cạnh $AB$ của tứ diện $ABCD$).

$$\Rightarrow \sin(AB) = \sin(CD); \quad \sin(AC) = \sin(BD); \quad \sin(AD) = \sin(BC).$$

Vậy là $\sin$ các góc nhị diện đối thì bằng nhau trong khi ta lại cần độ dài các cạnh đối bằng nhau $\Rightarrow$ có sự bằng nhau giữa các tỉ số: *«độ dài một cạnh chia cho sin của góc nhị diện tương ứng»*. Thế là xuất hiện nghi vấn: có phải trong tứ diện đang xét chúng ta có dãy đẳng thức kiểu như đẳng thức sin trong tam giác, mà cụ thể là:

$$\frac{AB}{\sin(AB)} = \frac{CD}{\sin(CD)}; \qquad \frac{AC}{\sin(AC)} = \frac{BD}{\sin(BD)}; \qquad \frac{BC}{\sin(BC)} = \frac{AD}{\sin(AD)}? \qquad (2)$$

### Xây dựng công thức thể tích và định lí hàm số sin cho tứ diện

Lại quay về quá khứ, ta thấy: khi chứng minh định lí sin cho tam giác ngoài phương pháp thông thường, người ta còn có thể sử dụng công thức tính diện tích:

$$S_{\triangle ABC} = \frac{1}{2}ab\sin C = \frac{1}{2}bc\sin A = \frac{1}{2}ca\sin B.$$

Vì thế ta cũng tìm cách biểu diễn thể tích tứ diện theo diện tích $2$ mặt bên và sin của góc nhị diện tạo bởi $2$ mặt đó, nghĩa là:

$$V_{ABCD} = k \cdot S_{ABC} \cdot S_{BDC} \cdot \sin(BC)?$$

Kiểm tra lại thì thấy vế trái có đơn vị là lập phương của đơn vị dài còn vế phải lại là lũy thừa $4$ của đơn vị dài nên cần chia vế phải cho độ dài một cạnh nào đó; linh cảm toán học sẽ mách bảo rằng đó chính là cạnh $BC$. Vậy ta dự đoán:

$$V_{ABCD} = k \cdot S_{ABC} \cdot S_{DBC} \cdot \frac{\sin(BC)}{BC} \qquad (\text{số } k \text{ tìm sau}).$$

**Chứng minh dự đoán:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/209/figures/fig-07-h2.svg' | relative_url }}" alt="Các đường cao KA, HA' và HD hạ xuống cạnh BC để tính thể tích tứ diện ABCD">
  <figcaption>Hình 2</figcaption>
</figure>

$$\begin{aligned}
V_{ABCD} &= \frac{1}{3}BC \cdot S_{\triangle DHA'} = \frac{1}{3}BC \cdot \frac{1}{2}DH \cdot HA' \cdot \sin(BC) \\
&= \frac{1}{6}(BC \cdot DH) \cdot (KA \cdot BC) \cdot \frac{\sin(BC)}{BC} = \frac{2}{3}S_{DBC} \cdot S_{ABC} \cdot \frac{\sin(BC)}{BC}.
\end{aligned}$$

Vậy:

$$V_{ABCD} = \frac{2}{3}S_{DBC} \cdot S_{ABC} \cdot \frac{\sin(BC)}{BC}. \qquad (3)$$

Từ $(3)$ kết hợp với $(1)$ không những có $(2)$ mà lại còn có dãy đẳng thức «mạnh hơn» $(2)$:

$$\frac{AB}{\sin(AB)} = \frac{CD}{\sin(CD)} = \frac{AC}{\sin(AC)} = \frac{BD}{\sin(BD)} = \frac{BC}{\sin(BC)} = \frac{AD}{\sin(AD)}.$$

Không ngừng lại ở đó, mà chú ý rằng từ $(3)$ còn có:

$$V_{ABCD}^2 = \frac{4}{9} S_{ABC} \cdot S_{BCD} \cdot S_{CDA} \cdot S_{DAB} \cdot \frac{\sin(BC)}{BC} \cdot \frac{\sin(AD)}{AD}.$$

Từ đó ta được các hệ thức sau đây, gọi là **định lí hàm số sin cho tứ diện bất kì (dạng thứ nhất)**:

$$\frac{AB}{\sin(AB)} \cdot \frac{CD}{\sin(CD)} = \frac{AC}{\sin(AC)} \cdot \frac{BD}{\sin(BD)} = \frac{BC}{\sin(BC)} \cdot \frac{AD}{\sin(AD)}.$$

Nếu chọn $D$ nằm trên trục của vòng tròn ngoại tiếp $\triangle ABC \Rightarrow DA = DB = DC \Rightarrow$

$$\frac{AB}{\sin(AB)\cdot\sin(CD)} = \frac{AC}{\sin(AC)\cdot\sin(BD)} = \frac{BC}{\sin(BC)\cdot\sin(AD)}.$$

Lấy giới hạn khi $D$ tiến ra vô cực với chú ý:

$$\lim_{D\to\infty}\sin(AB) = \lim_{D\to\infty}\sin(BC) = \lim_{D\to\infty}\sin(CA) = 1,$$

$$\lim_{D\to\infty}\sin(DA) = \sin A, \qquad \lim_{D\to\infty}\sin(DB) = \sin B, \qquad \lim_{D\to\infty}\sin(DC) = \sin C,$$

ta có:

$$\frac{AB}{\sin C} = \frac{BC}{\sin A} = \frac{CA}{\sin B},$$

đó chính là công thức sin cho tam giác mà chúng ta đều đã biết. Giờ đây ta có thể khẳng định rằng: công thức sin cho tam giác $ABC$ chỉ là trường hợp riêng của công thức sin trong tứ diện $DABC$, trong đó $D$ chạy trên trục của đường tròn ngoại tiếp $\triangle ABC$ và tiến ra xa vô tận.

### Lời bình

Mặc dù lời giải ban đầu cho bài toán không dễ của ta đã là một lời giải đẹp, mặc dù ý định ban đầu: định lượng đẳng thức $(1)$ (tìm lời giải đại số) gặp phải khó khăn lớn, vì trong không gian ít có những đẳng thức biểu diễn mối liên hệ giữa các cạnh và các góc với nhau, song với một vài suy luận có lí, không những chúng ta chỉ đạt được mục đích đã đề ra: *«Tìm thêm lời giải nữa cho một bài toán»* mà còn gặt hái được những kết quả đẹp đến bất ngờ. Đó cũng là một cách học mà tôi cho rằng các bạn trẻ cần lưu ý. Trên đây chỉ là một dạng định lí hàm số sin đối với tứ diện, tương tự định lí hàm số sin trong tam giác có thể còn một vài dạng khác nữa của định lí hàm số sin đối với tứ diện. Tác giả bài này xin nhường lại để các bạn tìm hiểu thêm. Chúc các bạn thành công.

**Nhận xét thêm (của tòa soạn):** Trên đây cũng chỉ là một phương pháp chứng minh định lí hàm số sin trong tứ diện (sử dụng thể tích). Người ta cũng có thể suy ra định lí này bằng cách sử dụng các định lí hàm số sin đối với tam giác và đối với góc tam diện.

*Trịnh Bằng Giang*
