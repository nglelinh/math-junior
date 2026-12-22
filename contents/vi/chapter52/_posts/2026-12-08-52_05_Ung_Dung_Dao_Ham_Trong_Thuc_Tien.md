---
layout: post
title: "Ứng dụng đạo hàm để giải quyết bài toán tối ưu thực tiễn"
chapter: '52'
order: 5
lang: vi
categories:
- chapter52
lesson_type: required
excerpt: "Mô hình hoá bài toán tối ưu thực tế (cắt hộp thể tích lớn nhất, chi phí vật liệu nhỏ nhất, tối đa hoá lợi nhuận) bằng đạo hàm."
---

Một xưởng bao bì có tấm bìa hình vuông cạnh $12\text{ cm}$ muốn cắt $4$ góc vuông để gấp thành chiếc hộp không nắp sao cho đựng được **thể tích lớn nhất**. Cắt góc quá nhỏ thì hộp thấp tè; cắt góc quá to thì đáy hộp bé xíu! Đạo hàm giúp ta tìm chính xác điểm cân bằng vàng $V'(x) = 0$ — nơi thể tích đạt đỉnh tối đa!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- chuyển một bài toán thực tiễn bằng lời văn thành **hàm mục tiêu một biến $f(x)$** kèm **miền điều kiện thực tế** của biến $x$;
- sử dụng đạo hàm và bảng biến thiên để tìm giá trị tối ưu (lớn nhất hoặc nhỏ nhất) trong các bài toán **hình học**, **kinh tế**, **vật lí và vận tải**;
- kiểm tra và diễn giải ý nghĩa thực tế của nghiệm tối ưu tìm được.

</div>

## Bài toán mở đầu

Một chiếc thuyền đang ở trên một hòn đảo $A$ cách điểm gần nhất $H$ trên bờ biển thẳng một khoảng $AH = 3\text{ km}$. Người lái thuyền muốn đi tới một bến tàu $B$ nằm trên bờ biển, cách $H$ một khoảng $HB = 5\text{ km}$. Biết vận tốc chèo thuyền trên nước là $4\text{ km/h}$ và vận tốc chạy bộ trên bờ là $5\text{ km/h}$. Nếu chèo thẳng vào $H$ rồi chạy bộ dọc bờ biển, tổng thời gian hết $\dfrac{3}{4} + \dfrac{5}{5} = 1{,}75\text{ giờ}$. Nếu chèo thẳng một mạch tới $B$, quãng đường dài $\sqrt{3^2 + 5^2} = \sqrt{34}\text{ km}$, hết $\dfrac{\sqrt{34}}{4} \approx 1{,}458\text{ giờ}$. Liệu có cách chèo vào một điểm trung gian $M$ trên bờ (giữa $H$ và $B$) rồi chạy bộ phần còn lại để thời gian di chuyển còn **nhanh hơn nữa** không?

**Câu hỏi:** Làm thế nào để mô hình hóa bài toán chọn điểm cập bờ (hay bài toán sản xuất, thiết kế bao bì) thành một hàm số một biến, và tại sao đạo hàm giúp ta tìm ra phương án tối ưu mà không cần thử vô số trường hợp?

## Trực giác và Khám phá

Mọi bài toán tối ưu thực tiễn đều là cuộc **đánh đổi giữa hai xu hướng đối nghịch**:
- Khi cắt góc tấm bìa kích thước $x$ lớn hơn: chiều cao hộp tăng lên, nhưng diện tích đáy $(12 - 2x)^2$ lại co nhỏ lại.
- Khi chèo thuyền cập bờ ở điểm $M$ cách $H$ một đoạn $x$ gần $B$ hơn: quãng đường chạy bộ giảm, nhưng quãng đường chèo thuyền chậm lại tăng.
- Khi tăng giá bán một mặt hàng: tiền lãi trên mỗi sản phẩm tăng, nhưng số lượng khách mua lại giảm!

Chính sự kéo co giữa hai xu hướng này tạo nên một **đỉnh cực đại** (hoặc **đáy cực tiểu**) trên đồ thị hàm mục tiêu. Đạo hàm $f'(x)$ đo tốc độ thay đổi ròng của hai xu hướng đó: tại đúng điểm $f'(x_0) = 0$, lợi ích tăng thêm vừa bằng chi phí mất đi — đó là **điểm tối ưu**!

Hãy kéo thanh trượt độ dài cạnh cắt góc $x$ trong hình minh hoạ tương tác dưới đây để thấy hình dạng tấm bìa thay đổi đồng thời chấm đỏ chạy tới đỉnh $V_{\max} = 128\text{ cm}^3$ trên đồ thị $V(x)$:

{% include interactive-frame.html path="interactives/chapter52/box-optimizer.html" title="Minh hoạ: Tối ưu cắt góc bìa gấp hộp" description="Kéo cạnh cắt x để tìm thể tích lớn nhất của hộp chữ nhật không nắp." height="450px" %}


### Video ngắn: Tối ưu thể tích hộp cắt góc bằng đạo hàm

Quan sát tấm bìa $12 \times 12$ và đồ thị $V(x) = x(12 - 2x)^2$ đồng bộ tìm điểm cân bằng tối ưu tại $x = 2$.

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5205-optimization-realworld.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5205-optimization-realworld.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**Quy trình 3 bước giải bài toán tối ưu bằng đạo hàm.**

1. **Bước 1 (Đặt biến và tìm miền điều kiện):** Chọn một đại lượng điều khiển làm ẩn $x$ (nếu có hai biến như chiều dài, chiều rộng thì dùng điều kiện ràng buộc để rút biến này theo biến kia), rồi xác định chính xác tập hợp các giá trị hợp lí $D$ (thường là đoạn $[a; b]$ hoặc khoảng $(a; b)$).
2. **Bước 2 (Thiết lập hàm mục tiêu):** Biểu diễn đại lượng cần tối ưu (thể tích $V(x)$, diện tích $S(x)$, chi phí $C(x)$, lợi nhuận $L(x)$, thời gian $T(x)$...) thành hàm số $f(x)$ trên $D$.
3. **Bước 3 (Tìm GTLN / GTNN và kết luận):** Tính $f'(x)$, giải $f'(x) = 0$, lập bảng biến thiên trên $D$ (hoặc so sánh với hai đầu mút nếu $D = [a; b]$) để tìm giá trị tối ưu và trả lời đúng yêu cầu đề bài.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp.**

- **Quên kiểm tra nghiệm $f'(x) = 0$ là cực đại hay cực tiểu:** Không phải cứ giải $f'(x) = 0$ ra một nghiệm $x_0$ là mặc định đó là đáp án! Bắt buộc phải lập bảng biến thiên (hoặc kiểm tra dấu $f''(x_0)$) để chắc chắn $x_0$ cho giá trị **lớn nhất** (khi đề hỏi max) hoặc **nhỏ nhất** (khi đề hỏi min).
- **Quên điều kiện thực tế của ẩn:** Ví dụ khi cắt góc hình vuông cạnh $12\text{ cm}$, phải có cả $x > 0$ lẫn $12 - 2x > 0 \implies 0 < x < 6$. Nếu không đặt điều kiện, ta có thể nhận nhầm nghiệm $x = 6$ (làm đáy hộp bằng $0$!).
- **Đọc nhầm câu hỏi:** Đề bài có thể hỏi giá trị tối ưu ($V_{\max}, L_{\max}$) hoặc hỏi giá trị biến tại điểm tối ưu (kích thước $x$, giá bán $p$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Bài toán gấp hộp kinh điển).** Từ tấm bìa vuông cạnh $12\text{ cm}$, cắt ở bốn góc bốn hình vuông cạnh $x$ ($\text{cm}$) rồi gấp lên thành hộp chữ nhật không nắp. Tìm $x$ để thể tích hộp lớn nhất.

- **Bước 1:** Điều kiện kích thước dương: $x > 0$ và $12 - 2x > 0 \implies x \in (0; 6)$.
- **Bước 2:** Chiều cao hộp là $x$, đáy là hình vuông cạnh $12 - 2x$, nên hàm thể tích là:
  $$V(x) = x(12 - 2x)^2 = 4x^3 - 48x^2 + 144x \quad \text{trên } (0; 6).$$
- **Bước 3:** Đạo hàm $V'(x) = 12x^2 - 96x + 144 = 12(x^2 - 8x + 12) = 0 \iff x = 2 \in (0; 6)$ hoặc $x = 6 \notin (0; 6)$.
  Lập bảng biến thiên trên $(0; 6)$: $V'(x) > 0$ trên $(0; 2)$ và $V'(x) < 0$ trên $(2; 6)$.
  Vậy thể tích lớn nhất đạt tại **$x = 2\text{ cm}$** với $V_{\max} = 2 \cdot 8^2 = 128\text{ cm}^3$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Bài toán kinh tế tối đa hóa doanh thu).** Một khách sạn có $50$ phòng. Nếu cho thuê với giá $400\,000$ đồng/ngày thì tất cả các phòng đều có khách thuê. Người quản lí nhận thấy cứ tăng giá thêm $20\,000$ đồng/ngày thì có thêm $2$ phòng bị bỏ trống. Hỏi khách sạn nên niêm yết giá phòng bao nhiêu để **tổng doanh thu** mỗi ngày là lớn nhất?

- **Bước 1:** Gọi $x$ là số lần tăng giá thêm $20\,000$ đồng (điều kiện $0 \le x \le 25$, để số phòng thuê $50 - 2x \ge 0$).
- **Bước 2:** Giá mỗi phòng là $400 + 20x$ (nghìn đồng), số phòng có khách là $50 - 2x$. Tổng doanh thu (nghìn đồng) là:
  $$R(x) = (400 + 20x)(50 - 2x) = -40x^2 + 200x + 20\,000.$$
- **Bước 3:** $R'(x) = -80x + 200 = 0 \iff x = 2{,}5 \in [0; 25]$.
  Vì $R'(x) > 0$ trên $(0; 2{,}5)$ và $R'(x) < 0$ trên $(2{,}5; 25)$, doanh thu đạt cực đại tại $x = 2{,}5$.
- Giá phòng tối ưu là $400 + 20(2{,}5) = 450$ nghìn đồng ($450\,000$ đồng/ngày), khi đó cho thuê $45$ phòng và thu về $450 \times 45 = 20\,250\,000$ đồng/ngày.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bài toán chèo thuyền mở đầu — thời gian di chuyển ngắn nhất).** Giải bài toán ở phần mở đầu: điểm $A$ cách bờ $AH = 3\text{ km}$, $HB = 5\text{ km}$, vận tốc chèo $4\text{ km/h}$, chạy bộ $5\text{ km/h}$. Tìm điểm cập bờ $M$ cách $H$ một đoạn $x$ ($\text{km}$) để thời gian đến $B$ ngắn nhất.

- **Bước 1:** Đặt $HM = x$ với $x \in [0; 5]$ ($\text{km}$). Khi đó quãng đường chèo thuyền là $AM = \sqrt{x^2 + 9}$, quãng đường chạy bộ là $MB = 5 - x$.
- **Bước 2:** Tổng thời gian di chuyển (giờ) là:
  $$T(x) = \dfrac{\sqrt{x^2 + 9}}{4} + \dfrac{5 - x}{5} \quad \text{trên } [0; 5].$$
- **Bước 3:** Tính đạo hàm:
  $$T'(x) = \dfrac{x}{4\sqrt{x^2 + 9}} - \dfrac{1}{5} = 0 \iff 5x = 4\sqrt{x^2 + 9} \iff 25x^2 = 16(x^2 + 9) \iff 9x^2 = 144 \iff x = 4 \in [0; 5].$$
- Tính các giá trị tại hai đầu mút và điểm dừng:
  - $T(0) = \dfrac{3}{4} + 1 = 1{,}75$ giờ;
  - $T(4) = \dfrac{\sqrt{16 + 9}}{4} + \dfrac{5 - 4}{5} = \dfrac{5}{4} + \dfrac{1}{5} = \mathbf{1{,}45}$ giờ ($1$ giờ $27$ phút);
  - $T(5) = \dfrac{\sqrt{34}}{4} \approx 1{,}458$ giờ.
- Vậy người lái thuyền nên cập bờ tại điểm $M$ cách $H$ đúng **$4\text{ km}$** (tức cách $B$ là $1\text{ km}$) để đạt thời gian ngắn nhất $1{,}45$ giờ!
</div>

## Ứng dụng

Bài toán tối ưu bằng đạo hàm là nền tảng của **thiết kế kĩ thuật, logistics và kinh tế lượng**:

- **Thiết kế bao bì tiết kiệm vật liệu:** Các lon nước ngọt hình trụ ngoài đời thực thường có tỉ lệ chiều cao gần bằng đường kính đáy ($h = 2R$) — chính là nghiệm tối ưu giúp tốn ít nhôm nhất cho cùng một thể tích $V$ (xem Bài tập 3 ở mục Luyện tập thêm!).
- **Định luật khúc xạ ánh sáng (Nguyên lí Fermat):** Ánh sáng truyền từ môi trường này sang môi trường khác luôn chọn con đường mất **ít thời gian nhất**, tương tự hệt như bài toán người chèo thuyền ở Ví dụ 3! Khi giải $T'(x) = 0$, ta thu được $\dfrac{\sin i}{v_1} = \dfrac{\sin r}{v_2}$ — chính là **định luật khúc xạ Snell** trong Vật lí!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa bài toán tối ưu hàng rào 100 m]({{ site.baseurl }}/public/images/chapter52/ex_52_05_fence_100m.svg)

**Câu 1.** Một người nông dân có $100\text{ m}$ lưới B40 muốn rào một khu đất hình chữ nhật sát một bức tường gạch sẵn có (bức tường làm một cạnh, chỉ cần rào $3$ cạnh còn lại). Tìm diện tích lớn nhất của khu đất có thể rào được.

<details markdown="1">
<summary>Đáp án</summary>

Gọi độ dài hai cạnh vuông góc với tường là $x$ ($0 < x < 50$), cạnh song song với tường là $100 - 2x$.
Diện tích $S(x) = x(100 - 2x) = 100x - 2x^2$.
$S'(x) = 100 - 4x = 0 \iff x = 25\text{ m}$ (cạnh kia $50\text{ m}$).
Diện tích lớn nhất là $S(25) = 25 \times 50 = 1\,250\text{ m}^2$.

</details>

**Câu 2.** Một vật được ném thẳng đứng lên trên với độ cao $h(t) = -4{,}9t^2 + 19{,}6t + 1{,}5$ (mét, $t \ge 0$ tính bằng giây). Tìm độ cao cực đại mà vật đạt được.

<details markdown="1">
<summary>Đáp án</summary>

$h'(t) = -9{,}8t + 19{,}6 = 0 \iff t = 2\text{ giây}$.
Vì $h''(t) = -9{,}8 < 0$, vật đạt độ cao lớn nhất tại $t = 2\text{ s}$:
$h_{\max} = -4{,}9(4) + 19{,}6(2) + 1{,}5 = -19{,}6 + 39{,}2 + 1{,}5 = 21{,}1\text{ m}$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa quỹ đạo ném đứng và độ cao cực đại]({{ site.baseurl }}/public/images/chapter52/ex_52_05_projectile_h.svg)

**Câu 3.** Trong bài toán cắt góc tấm bìa vuông cạnh $12\text{ cm}$ (Ví dụ 1), nếu ta đổi kích thước tấm bìa thành cạnh $a\text{ cm}$ tùy ý ($a > 0$), thì cạnh hình vuông cắt bỏ $x$ bằng bao nhiêu phần của $a$ để thể tích hộp lớn nhất?

<details markdown="1">
<summary>Đáp án</summary>

Ta có $V(x) = x(a - 2x)^2$ với $x \in \left(0; \dfrac{a}{2}\right)$.
$V'(x) = (a - 2x)^2 + x \cdot 2(a - 2x)(-2) = (a - 2x)(a - 6x) = 0 \iff x = \dfrac{a}{6}$ (vì $x = \dfrac{a}{2}$ loại).
Vậy luôn cắt đúng bằng **$\dfrac{1}{6}$ cạnh tấm bìa** ($x = \dfrac{a}{6}$)! Kiểm tra với $a = 12 \implies x = 2\text{ cm}$.

</details>

**Câu 4.** Một xưởng sản xuất $x$ sản phẩm với hàm doanh thu $R(x)$ và hàm chi phí $C(x)$, nên hàm lợi nhuận là $L(x) = R(x) - C(x)$. Tại mức sản lượng $x_0$ tối đa hóa lợi nhuận ($L'(x_0) = 0$), mối quan hệ giữa doanh thu biên $R'(x_0)$ và chi phí biên $C'(x_0)$ là gì?

<details markdown="1">
<summary>Đáp án</summary>

$L'(x_0) = R'(x_0) - C'(x_0) = 0 \iff R'(x_0) = C'(x_0)$.
Điều này có ý nghĩa kinh tế sâu sắc: lợi nhuận đạt tối đa khi **doanh thu biên bằng chi phí biên** (bán thêm $1$ sản phẩm không còn tạo ra chênh lệch lãi ròng).

</details>

### Bậc 3: Phân tích và Chứng minh

**Câu 5.** Một trang sách hình chữ nhật có diện tích phần chữ in là $384\text{ cm}^2$. Lề trên và lề dưới đều rộng $3\text{ cm}$, lề trái và lề phải đều rộng $2\text{ cm}$. Tìm kích thước của trang sách để **diện tích toàn bộ trang sách** nhỏ nhất (tiết kiệm giấy nhất).

<details markdown="1">
<summary>Đáp án</summary>

Gọi chiều rộng và chiều dài phần chữ in là $x$ và $y$ ($\text{cm}$, $x, y > 0$), ta có $xy = 384 \implies y = \dfrac{384}{x}$.
Kích thước toàn bộ trang sách là $(x + 4)$ và $(y + 6)$. Diện tích trang sách:
$$S(x) = (x + 4)\left(\dfrac{384}{x} + 6\right) = 384 + 6x + \dfrac{1\,536}{x} + 24 = 408 + 6x + \dfrac{1\,536}{x}.$$
Tính đạo hàm: $S'(x) = 6 - \dfrac{1\,536}{x^2} = 0 \iff x^2 = 256 \iff x = 16\text{ cm}$, suy ra $y = \dfrac{384}{16} = 24\text{ cm}$.
Vậy kích thước trang sách tối ưu là rộng $16 + 4 = 20\text{ cm}$, dài $24 + 6 = 30\text{ cm}$ (diện tích $600\text{ cm}^2$).

</details>

**Câu 6.** Một chiếc thang dài $5\text{ m}$ tựa vào tường thẳng đứng. Đầu dưới trượt ra xa tường với vận tốc $0{,}6\text{ m/s}$. Hỏi khi đầu dưới cách tường $3\text{ m}$ thì đầu trên trượt xuống với vận tốc bao nhiêu? *(Gợi ý: liên hệ đạo hàm của $x^2 + y^2 = 25$ theo thời gian $t$.)*

<details markdown="1">
<summary>Đáp án</summary>

Gọi khoảng cách từ đầu dưới đến chân tường là $x(t)$ và độ cao đầu trên là $y(t)$. Khi $x = 3\text{ m}$ thì $y = \sqrt{25 - 9} = 4\text{ m}$.
Từ $x^2 + y^2 = 25$, lấy đạo hàm hai vế theo $t$ (quy tắc hàm hợp):
$$2x \cdot x'(t) + 2y \cdot y'(t) = 0 \implies y'(t) = -\dfrac{x}{y}x'(t) = -\dfrac{3}{4} \cdot 0{,}6 = -0{,}45\text{ m/s}.$$
Vậy đầu trên trượt xuống với vận tốc $0{,}45\text{ m/s}$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Câu 7.** Trong một bài toán tìm chi phí nhỏ nhất $C(x) = x + \dfrac{100}{x}$ trên đoạn $[1; 8]$, bạn Hùng giải $C'(x) = 1 - \dfrac{100}{x^2} = 0 \iff x = 10$, rồi viết: *"Không có nghiệm trên $(1; 8)$ nên bài toán vô nghiệm, không có chi phí nhỏ nhất."* Bạn Hùng kết luận đúng hay sai?

<details markdown="1">
<summary>Đáp án</summary>

Bạn Hùng kết luận **sai**! Vì $C(x)$ liên tục trên đoạn đóng $[1; 8]$ và $C'(x) < 0$ với mọi $x \in [1; 8]$ (hàm **nghịch biến** hoàn toàn trên $[1; 8]$), nên $C(x)$ chắc chắn đạt giá trị nhỏ nhất ngay tại đầu mút bên phải $x = 8$: $\min_{[1; 8]} C(x) = C(8) = 8 + 12{,}5 = 20{,}5$.

</details>

**Câu 8.** So sánh hai bài toán:
- (A) Một bể nước hình hộp chữ nhật **không nắp**, đáy vuông, thể tích $V = 32\text{ m}^3$: tìm kích thước để diện tích vật liệu nhỏ nhất.
- (B) Một bể nước hình hộp chữ nhật **có nắp**, đáy vuông, thể tích $V = 32\text{ m}^3$: tìm kích thước để diện tích vật liệu nhỏ nhất.
Tại sao bài toán (B) cho ra **hình lập phương**, còn bài toán (A) thì chiều cao lại bằng **một nửa** cạnh đáy?

<details markdown="1">
<summary>Đáp án</summary>

- Ở bài (B) có $2$ mặt đáy và $4$ mặt bên nên $S = 2x^2 + 4xh = 2x^2 + \dfrac{128}{x}$, đạo hàm $4x - \dfrac{128}{x^2} = 0 \iff x = \sqrt[3]{32} \approx 3{,}17\text{ m}$ và $h = \dfrac{32}{x^2} = x$ (hình lập phương đối xứng hoàn toàn $6$ mặt).
- Ở bài (A) chỉ có **$1$ mặt đáy**, nên $S = x^2 + \dfrac{128}{x}$, đạo hàm $2x - \dfrac{128}{x^2} = 0 \iff x^3 = 64 \iff x = 4\text{ m}$ và $h = \dfrac{32}{16} = 2\text{ m} = \dfrac{x}{2}$ (bể rộng và thấp hơn để tận dụng việc không tốn vật liệu làm nắp!).

</details>

### Bậc 5: Khám phá mở rộng

**Câu 9.** Một người muốn làm một lon nước ngọt hình trụ có thể tích $V$ cố định, nhưng **vật liệu làm nắp trên và đáy dưới đắt gấp đôi** vật liệu làm thân lon! Hãy thiết lập hàm chi phí vật liệu và dùng đạo hàm tìm tỉ lệ $\dfrac{h}{R}$ tối ưu mới (xem chiều cao lúc này có còn bằng $2R$ nữa không!).

**Câu 10.** Trong bài toán chèo thuyền ở Ví dụ 3, nếu thay vận tốc chạy bộ trên bờ từ $5\text{ km/h}$ thành **$3\text{ km/h}$** (chậm hơn cả chèo thuyền $4\text{ km/h}$!), kết quả tính toán $T'(x) = 0$ sẽ cho ra điều gì? Điều này có ý nghĩa trực quan ra sao?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Một mảnh vườn hình chữ nhật có chu vi $40\text{ m}$. Tìm chiều dài và chiều rộng để diện tích mảnh vườn lớn nhất.

<details>
<summary>Đáp án</summary>

Nửa chu vi $20\text{ m}$. Gọi chiều rộng là $x \in (0; 20)$, chiều dài là $20 - x$.
Diện tích $S(x) = x(20 - x) = 20x - x^2 \implies S'(x) = 20 - 2x = 0 \iff x = 10\text{ m}$.
Vậy diện tích lớn nhất bằng $100\text{ m}^2$ khi mảnh vườn là **hình vuông cạnh $10\text{ m}$**.

</details>

**Bài tập 2 (Thông hiểu).** Một công ty sản xuất $x$ sản phẩm mỗi ngày ($1 \le x \le 100$) với tổng chi phí $C(x) = x^2 + 20x + 400$ (nghìn đồng). Tìm $x$ để chi phí trung bình cho mỗi sản phẩm $\overline{C}(x) = \dfrac{C(x)}{x}$ là nhỏ nhất.

<details>
<summary>Đáp án</summary>

$\overline{C}(x) = x + 20 + \dfrac{400}{x}$ ($x \in [1; 100]$).
$\overline{C}'(x) = 1 - \dfrac{400}{x^2} = 0 \iff x = 20 \in [1; 100]$.
Tại $x = 20$: $\overline{C}(20) = 20 + 20 + 20 = 60$ nghìn đồng/sản phẩm (nhỏ nhất).

</details>

**Bài tập 3 (Vận dụng).** Một lon nước ngọt hình trụ có thể tích cố định $V = 250\pi\text{ cm}^3$. Tính bán kính đáy $R$ để diện tích toàn phần (tức lượng vỏ nhôm cần dùng) là nhỏ nhất.

<details>
<summary>Đáp án</summary>

Từ $\pi R^2 h = 250\pi \implies h = \dfrac{250}{R^2}$.
Diện tích toàn phần: $S(R) = 2\pi R^2 + 2\pi R \cdot \dfrac{250}{R^2} = 2\pi\left(R^2 + \dfrac{250}{R}\right)$ ($R > 0$).
$S'(R) = 2\pi\left(2R - \dfrac{250}{R^2}\right) = 0 \iff R^3 = 125 \iff R = 5\text{ cm}$ (lúc đó $h = 10\text{ cm} = 2R$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Mọi bài toán tối ưu thực tiễn đều đi theo $3$ bước: **Đặt ẩn + điều kiện thực tế $\to$ Lập hàm mục tiêu $f(x)$ $\to$ Giải $f'(x) = 0$ và lập bảng biến thiên**.
- Kết nối học sâu: Đây chính là nền tảng của **Bài toán tối ưu** trong khoá Giải tích và Tối ưu hoá!
</div>
