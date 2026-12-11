---
layout: thtt_article
title: "Vận dụng phép tương tự để tập dượt sáng tạo toán học"
slug: "01-van-dung-phep-tuong-tu-de-tap-duot-sang-tao-toan-hoc"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Quốc Trinh"
issue: 115
month: "9"
year: 1980
magazine_pages: "1–4"
lang: vi
permalink: /thtt/115/01-van-dung-phep-tuong-tu-de-tap-duot-sang-tao-toan-hoc/
---

**§1.** Tính từ «tương tự» được giảng nghĩa trong *«Từ điển tiếng Việt»* (của Nhà xuất bản Khoa học Xã hội – Hà Nội – 1977) là: «có một số mặt hoặc nhiều mặt giống nhau».

Trong phép tương tự, theo Đ. P. Gorki (trong *«Lôgic học»*, Nhà xuất bản Giáo dục – Hà Nội – 1974): «phép suy luận trong đó từ chỗ hai đối tượng giống nhau ở một số dấu hiệu ta rút ra kết luận rằng các đối tượng này giống nhau ở một số dấu hiệu khác».

Hai đối tượng $A$ và $B$ có các dấu hiệu (hay thuộc tính) chung $a, b, c$ và đối tượng $A$ có dấu hiệu riêng $d$ thì ta rút ra kết luận dự đoán rằng: $B$ cũng có dấu hiệu $d$.

Có thể biểu diễn sơ đồ của phép tương tự như sau:

$$\frac{\begin{array}{l} A \text{ và } B \text{ cùng có các dấu hiệu } a, b, c. \\ A \text{ có dấu hiệu riêng } d. \end{array}}{\text{Có thể dự đoán: } B \text{ cũng có dấu hiệu } d.}$$

Kết luận của phép tương tự chỉ là một điều dự đoán: dự đoán đó có thể đúng, có thể sai.

Trong toán học, ta hay dùng đến «tương tự» trong các trường hợp sau, trong các cách diễn đạt sau:

- Hai đối tượng nào đó của toán học có tính chất tương tự.
- Hai quan hệ nào đó của toán học là tương tự.
- Với «phương pháp chứng minh tương tự»...
- «Tương tự, ta có kết quả...» hay «ta có các kết quả tương tự...».

Về «tính chất tương tự», «quan hệ tương tự», ta sẽ đề cập ở các ví dụ sau. Riêng về ý «chứng minh tương tự» thì ta hiểu rằng với cách chứng minh theo cấu trúc lôgic đã trình bày khi chứng minh đối tượng $A$ (hay trường hợp $a$) nay ta thay $A$ bởi đối tượng $B$ (hay thay $a$ bởi trường hợp $b$) ta vẫn có kết luận như đã đề xuất. Vì việc trình bày lại một lần nữa sự chứng minh trên với $B$ (hay với trường hợp $b$) thì dài dòng thêm, không có gì mới khác và không cần thiết nên ta muốn được châm chước khi trình bày với ý «chứng minh tương tự ta có...» (chứ không trình bày lại đầy đủ sự chứng minh).

Với ý «ta có các kết quả tương tự» ta hiểu như sau:

Ví dụ, khi tính diện tích hình tam giác có cạnh $a$ và đường cao tương ứng với cạnh $a$ là $h_a$, ta có $S = \frac{1}{2} a h_a$. Các cạnh $a, b, c$ hoàn toàn có vai trò như nhau, «bình đẳng» với nhau trong tam giác ấy nên nếu lấy các cạnh $b, c$ với các đường cao tương ứng là $h_b, h_c$ thì ta suy ra được các kết quả tương tự $S = \frac{1}{2} b h_b$, $S = \frac{1}{2} c h_c$.

Hay sau khi đã chứng minh được bình phương cạnh $a$ trong hình tam giác $ABC$ có các cạnh $a, b, c$ là:

$$a^2 = b^2 + c^2 - 2bc\cos A$$

thì với các cạnh $b, c$ còn lại, ta không phải trình bày lại sự chứng minh và có quyền suy ra các kết quả tương tự là:

$$\begin{aligned}
b^2 &= a^2 + c^2 - 2ac\cos B, \\
c^2 &= a^2 + b^2 - 2ab\cos C.
\end{aligned}$$

Các kết quả tương tự suy ra như vậy đều đúng.

---

**§2.** Sau đây ta sử dụng phép tương tự để tập dượt sáng tạo qua một số bài toán, một số định lý.

### Ví dụ 1

Ngay từ ở các lớp dưới, các bạn nhỏ cũng có thể tập dượt như vậy.

Cho bài toán sau đây ở lớp sáu:

**Bài toán 1.** *Chứng minh rằng trong hình tam giác, ứng với cạnh dài hơn thì đường cao ngắn hơn.*

Vận dụng việc tính diện tích hình tam giác, ta chứng minh dễ dàng bài toán đó.

Giả sử các cạnh của hình tam giác là $a, b, c$ và các đường cao lần lượt tương ứng là $h_a, h_b, h_c$. Ngoài ra $a > b > c$, ta phải chứng minh rằng: $h_a < h_b < h_c$.

Theo diện tích của hình tam giác thì:

$$\frac{1}{2} a h_a = \frac{1}{2} b h_b = \frac{1}{2} c h_c. \tag{1}$$

Vì $a > b > c$ nên từ $(1)$ ta suy ra dễ dàng:

$$h_a < h_b < h_c.$$

Nhưng giải xong bài toán này rồi, bạn nên dùng phép tương tự (và tốt hơn nữa cả phép tổng quát hóa, đặc biệt hóa...) để xây dựng thêm các bài toán mới, các kết quả mới. Đó là cách «học một suy ra mười».

Thật vậy, trong hình tam giác ngoài đường cao còn có các đường đặc biệt khác nữa: trung tuyến, đường trung trực, đường phân giác. Trong hình tam giác, các đường cao đồng quy tại một điểm. Các trung tuyến, các đường trung trực, các đường phân giác cũng có tính chất đó. Đó là một tính chất chung của các đường đặc biệt này.

Nay ta thử nghiên cứu xem các đường đó có tính chất tương tự như tính chất của các đường cao nói ở bài toán 1 trên không.

Ta hãy dự đoán rằng:

**Bài toán 2.** *Trong hình tam giác, ứng với cạnh dài hơn thì trung tuyến ngắn hơn.*

Ta thử chứng minh điều dự đoán đó.

Ba trung tuyến của tam giác $ABC$ cắt nhau tại $G$ (hình 1). Ta lại có $AC > AB$. Ta thử chứng minh $BE < CF$.

Ta có $BG = \frac{2}{3} BE$ và $CG = \frac{2}{3} CF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/115/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1: Tam giác ABC với ba trung tuyến AD, BE, CF cắt nhau tại trọng tâm G">
  <figcaption>Hình 1</figcaption>
</figure>

Vì vậy muốn chứng minh $BE < CF$ ta có thể chứng minh $BG < CG$ cũng được.

Hai tam giác $ADB$ và $ADC$ có $AD$ chung, $DB = DC$ (vì $AD$ là đường trung tuyến) và $AB < AC$ theo giả thiết nên $\widehat{ADB} < \widehat{ADC}$. Hai tam giác $GDB$ và $GDC$ có $GD$ chung, $DB = DC$ và $\widehat{ADB} < \widehat{ADC}$ nên $BG < CG$.

Từ đó suy ra $BE < CF$.

Vậy điều ta dự đoán được chứng minh là đúng.

Tương tự, ta dự đoán thêm và chứng minh được các kết quả mới nữa sau đây:

**Bài toán 3.** *Trong hình tam giác, cạnh dài hơn thì gần tâm đường tròn ngoại tiếp hơn (cho lớp bảy).*

**Bài toán 4.** *Trong hình tam giác, ứng với cạnh dài hơn thì đường phân giác sẽ ngắn hơn (cho lớp sáu).*

Ta có thể chứng minh dễ dàng bài toán 3 nếu vận dụng mối quan hệ giữa các cạnh và khoảng cách từ tâm đường tròn ngoại tiếp tam giác đến các cạnh.

Còn bài toán 4 là bài toán khó nhất trong bốn bài toán trên và có nhiều cách giải khác nhau (dùng kiến thức của lớp sáu hoặc kiến thức của lớp tám hoặc kiến thức của lớp mười).

Các bạn tự giải lấy bài toán 4 này và có thể tham khảo các lời giải khác trong báo *Toán học và tuổi trẻ* ở các số 39 và 42.

### Ví dụ 2

*Ta có thể xem hình tam giác trong mặt phẳng tương tự với hình tứ diện trong không gian.*

Hai đường thẳng trong mặt phẳng không tạo nên một hình có diện tích hữu hạn nhưng ba đường thẳng có thể tạo nên hình tam giác có diện tích hữu hạn.

Trong không gian ba mặt phẳng không tạo nên một hình có thể tích hữu hạn nhưng bốn mặt phẳng có thể tạo được hình tứ diện, có thể tích hữu hạn.

Quan hệ của hình tam giác với mặt phẳng chứa nó cũng như quan hệ của hình tứ diện với không gian vì hình tam giác và hình tứ diện đều được giới hạn bởi một số tối thiểu yếu tố cơ bản. Sự tương tự giữa hình tam giác và hình tứ diện là ở chỗ đó.

Do đó sau khi đã nghiên cứu những yếu tố và những tính chất của hình tam giác ta thử dùng phép tương tự để dự đoán một số tính chất tương ứng của hình tứ diện.

Với hình tam giác, ta chứng minh được bài toán sau:

**Bài toán 5.** *Nếu $h_a, h_b, h_c$ là các đường cao của tam giác và $r$ là bán kính đường tròn nội tiếp tam giác đó thì*

$$\frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c} = \frac{1}{r}.$$

Nhờ phép tương tự, ta xây dựng và chứng minh được bài toán sau về hình tứ diện.

**Bài toán 5'.** *Nếu $h_a, h_b, h_c, h_d$ là các đường cao của hình tứ diện và $r$ là bán kính mặt cầu nội tiếp hình tứ diện thì*

$$\frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c} + \frac{1}{h_d} = \frac{1}{r}.$$

(Ngoài ra ta còn có thể xây dựng các bài toán khác nữa.)

### Ví dụ 3

*Ngoài ra ta cũng có thể xem hình tam giác trong mặt phẳng tương tự với hình chóp trong không gian theo một cách nhìn khác nữa* (còn hình tứ diện đã nói ở trên chỉ là một hình chóp đặc biệt).

Lấy một đoạn $AB$ và một điểm $C$ nằm ngoài đoạn $AB$. Nối $C$ với $A$, với $B$ ta tạo được hình tam giác $ABC$.

Lấy đa giác phẳng $MNPQR$ và điểm $S$ nằm ngoài mặt phẳng của $MNPQR$. Nối $S$ với các đỉnh của đa giác ấy ta tạo được hình chóp $SMNPQR$.

Với cách nhìn đó ta xem hình tam giác trong mặt phẳng tương tự với hình chóp trong không gian.

Qua ví dụ 2 và ví dụ 3, ta xem hình tam giác trong mặt phẳng tương tự với hình tứ diện hoặc hình chóp trong không gian. Cả hai cách nhìn đó đều hợp lý và mỗi cách có ý nghĩa riêng của nó.

Giữa hình học phẳng và hình học không gian có một số điểm tương tự chứ không phải chỉ có một sự tương tự duy nhất.

Một hình có thể xem tương tự với vài hình khác *tùy theo tính chất ta xét, tùy theo dấu hiệu ta muốn nghiên cứu, tùy theo mối quan hệ của các hình đó đối với một khái niệm ta đang nghiên cứu.*

*Chính với các cách nhìn với nhiều góc độ khác nhau đó mà ta mở rộng được phạm vi nghiên cứu, ta may mắn có nhiều khả năng sáng tạo, ta dễ tìm ra nhiều kết quả mới phong phú, nhiều vẻ.*

Nếu xem hình tam giác tương tự với hình tứ diện thì với những khái niệm sau đây của hình học phẳng: hình bình hành, hình chữ nhật, hình vuông, đường phân giác của góc ta kể ra các khái niệm tương ứng lần lượt của hình học không gian là: hình hộp, hình hộp chữ nhật, hình lập phương, mặt phân giác của góc nhị diện.

Dùng phép tương tự, với định lý sau đây của hình học phẳng: «Những đường phân giác của ba góc trong của hình tam giác cắt nhau tại một điểm, đó là tâm đường tròn nội tiếp hình tam giác», ta xây dựng được định lý sau:

«Các mặt phân giác của sáu góc nhị diện của hình tứ diện cắt nhau tại một điểm, đó là tâm mặt cầu nội tiếp hình tứ diện».

Còn nếu xem hình tam giác tương tự với hình chóp thì với các khái niệm sau đây của hình học phẳng: hình bình hành, hình chữ nhật, đường tròn ta kể ra các khái niệm tương ứng lần lượt của hình học không gian là: hình lăng trụ, hình lăng trụ đứng, hình cầu.

Ngoài ra ta cũng có thể dùng phép tương tự để biểu diễn mối tương quan giữa các hình phẳng và các vật thể trong không gian.

Ví dụ, ta có thể so sánh hình tam giác với hình bình hành trong hình học phẳng như so sánh hình chóp với hình lăng trụ trong hình học không gian.

Khả năng vận dụng toán học của bạn thể hiện ra bằng khả năng giải các bài toán, thực hành và vận dụng toán học, tìm được các cách chứng minh hay, phân tích có phê phán cách chứng minh của người khác, sử dụng thành thạo các phương pháp toán học và nhận thức rõ các khái niệm toán học trong những tình huống cụ thể, khác nhau.

Trong quá trình giải toán, bạn đã huy động và tổ chức, cách ly và liên hợp, nhận biết và hồi tưởng những kiến thức toán học thuộc các dạng khác nhau, phân nhóm chúng lại và bổ sung cho quan niệm của bạn về bài toán, cố gắng dự kiến lời giải, những nét đặc thù nào đó của lời giải hay một phần con đường dẫn đến lời giải.

Giải xong bài toán khó bạn cảm thấy hào hứng, toại nguyện, khoái trá. Nhưng *sự lao động toán học còn đòi hỏi chúng ta nhiều nữa về sự sáng tạo*: Ngoài việc giải các bài toán của thầy giáo, của các sách, các báo, từ các bài toán đó và với các công cụ như phép quy nạp, phép tương tự, phép tổng quát hóa, phép đặc biệt hóa..., chúng ta thử xây dựng các đầu bài toán mới rồi giải chúng. Việc làm đó nhân khả năng toán học của chúng ta lên rất nhanh.

Đó chính là tự *phát huy tính chủ động độc lập suy nghĩ sáng tạo, tập dượt nghiên cứu toán học.*

Có chủ động thì mới sáng tạo và nhờ có độc lập suy nghĩ sáng tạo mà trí thông minh được phát triển.

Muốn lên cao thì phải bắt đầu từ dưới thấp, muốn đi xa thì phải bắt đầu từ chỗ gần. Chúng ta phải tập dượt những thao tác tư duy và tập phát minh sáng tạo nhỏ qua các bài tập nhỏ từ lớp dưới để dần dần có những tìm tòi, phát minh lớn ở các lớp trên với những bài toán, những vấn đề tổng hợp hơn.

Chúng ta không coi thường những vấn đề nhỏ, những kết quả nhỏ. Nhiều giọt nước nhỏ hợp thành dòng sông lớn.

### Ví dụ 4

Ở lớp tám bạn đã học định lý:

«Tổng các bình phương các cạnh của hình bình hành bằng tổng các bình phương của hai đường chéo».

Xem hình hộp trong hình học không gian tương tự với hình bình hành trong hình học phẳng, ta xây dựng được định lý sau:

«Tổng các bình phương các cạnh của hình hộp bằng tổng các bình phương của các đường chéo của hình hộp».

Để sử dụng phép tương tự «suy» một vấn đề từ hình học phẳng sang hình học không gian, ta cần chỉ rõ sự xác định tương ứng giữa các đối tượng của mặt phẳng và các đối tượng của không gian.

Chẳng hạn, trong nhiều trường hợp, ta có sự tương ứng sau:

| Trong mặt phẳng | Trong không gian |
|---|---|
| Mặt phẳng | Không gian |
| Đường thẳng | Mặt phẳng |
| Điểm | Đường thẳng |

Sau đây là vài ví dụ minh họa:

**Trong mặt phẳng:**
- Hai *đường thẳng* phân biệt trong mặt phẳng hoặc là song song hoặc là cắt nhau.
- Hai *đường thẳng* cắt nhau chỉ tại một *điểm*.
- *Đường thẳng* chia mặt phẳng thành hai nửa đường thẳng *(nguyên bản: hai nửa mặt phẳng)*.

**Trong không gian:**
- Hai *mặt phẳng* phân biệt trong không gian hoặc là song song hoặc là cắt nhau.
- Hai *mặt phẳng* cắt nhau theo một *đường thẳng*.
- *Mặt phẳng* chia không gian thành hai nửa không gian *(nguyên bản in nhầm: hai nửa mặt phẳng)*.

Từ những bài toán sau đây về hình tam giác ta đã xây dựng được các bài toán tương tự về hình tứ diện.

**Bài toán 6.** *Nếu qua một điểm lấy ở cạnh đáy của hình tam giác ta dựng hai đường thẳng song song với hai cạnh bên $a, b$ và gọi $a_1, b_1$ là những phần của các đường thẳng đó lần lượt song song với $a$, với $b$ và nằm trong hình tam giác thì*

$$\frac{a_1}{a} + \frac{b_1}{b} = 1.$$

**Bài toán 6'.** *Nếu qua một điểm lấy ở đáy của hình tứ diện ta dựng các đường thẳng song song với các cạnh bên $a, b, c$ và gọi $a_1, b_1, c_1$ là những phần của các đường thẳng đó lần lượt song song với $a, b, c$ và nằm trong hình tứ diện thì*

$$\frac{a_1}{a} + \frac{b_1}{b} + \frac{c_1}{c} = 1.$$

**Bài toán 7.** *Nếu từ một điểm $O$ nằm trong hình tam giác ta dựng các đoạn thẳng $k_a, k_b, k_c$ lần lượt vuông góc với các cạnh $a, b, c$ của hình tam giác thì*

$$\frac{k_a}{h_a} + \frac{k_b}{h_b} + \frac{k_c}{h_c} = 1,$$

*trong đó $h_a, h_b, h_c$ là những đường cao của hình tam giác ứng với các cạnh $a, b, c$.*

**Bài toán 7'.** *Nếu từ một điểm $O$ nằm trong hình tứ diện ta dựng các đoạn thẳng $k_a, k_b, k_c, k_d$ lần lượt vuông góc với các mặt $a, b, c, d$ của hình tứ diện thì*

$$\frac{k_a}{h_a} + \frac{k_b}{h_b} + \frac{k_c}{h_c} + \frac{k_d}{h_d} = 1,$$

*trong đó $h_a, h_b, h_c, h_d$ là những đường cao của hình tứ diện ứng với các mặt $a, b, c, d$.*

*(còn nữa)*
