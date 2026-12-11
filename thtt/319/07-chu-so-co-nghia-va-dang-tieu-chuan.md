---
layout: thtt_article
title: "Chữ số có nghĩa và dạng tiêu chuẩn"
slug: "07-chu-so-co-nghia-va-dang-tieu-chuan"
section: "Tính toán cách nào?"
author: "Vũ Kim Thủy"
issue: 319
month: "01"
year: 2004
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/319/07-chu-so-co-nghia-va-dang-tieu-chuan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/photos/banner-tinh-toan-cach-nao.webp' | relative_url }}" alt="Chuyên mục Tính toán cách nào?">
</figure>

Trong các đề kiểm tra và thi toán của các nước, một điều dễ nhận thấy là có nhiều bài tập yêu cầu tính toán và các phép tính khá phức tạp. Trong nhiều bài toán có các yêu cầu khác nhau về độ chính xác, về cách xác định và thể hiện kết quả. Việc xác định kết quả khi sử dụng máy tính cũng có yêu cầu như vậy. Để có thể tiếp cận với cách thi và những yêu cầu của đề thi như thế, loạt bài của chúng tôi đề cập đến những vấn đề về yêu cầu và kĩ năng tính. Ở đây các ví dụ không chú ý nhiều đến lắt léo về tư duy mà chỉ đòi hỏi sự tuân theo nghiêm ngặt các quy định về kết quả tính toán bên cạnh sự chọn lựa một cách tính hợp lí và nhanh nhất, sai số nhỏ nhất... Các bạn chớ coi thường vấn đề này nếu bạn không muốn công lao tính toán thành mây khói khi để kết quả khác với yêu cầu của đề bài.

Trước hết chúng ta cần nắm vững hai khái niệm *chữ số có nghĩa* và *dạng tiêu chuẩn*.

### 1. Chữ số có nghĩa (Significant Figures)

Đây là quy ước và trong quy ước này thứ tự chữ số là tính từ bên trái sang phải.
- (i) Tất cả các chữ số khác không là *chữ số có nghĩa*.
- (ii) Chữ số $0$ nằm giữa các chữ số khác không là *chữ số có nghĩa*.
- (iii) Trong một số nguyên, các chữ số $0$ sau chữ số khác không cuối cùng có thể là chữ số có nghĩa hoặc là không có nghĩa (để phân biệt cần có ghi chú).
- (iv) Trong một số thập phân, các chữ số $0$ trước chữ số khác không đầu tiên là *chữ số không có nghĩa*.
- (v) Trong một số thập phân, các chữ số $0$ sau chữ số khác không cuối cùng là *chữ số có nghĩa*.

Như vậy vấn đề dễ nhầm lẫn khi sử dụng quy ước này là các con số $0$. Rắc rối nhất là trường hợp (iii). Nó có nguồn gốc thực tế là con số $30$ chỉ số học sinh của một lớp thì số $0$ này là hoàn toàn chính xác, trong khi số chỉ dân số một đô thị là $1\,300\,000$ người thì các con số $0$ chỉ là tương đối.

Trường hợp (v) cũng bắt nguồn từ một thực tế. Nếu nói chiều dài cái bàn là $1{,}20\text{ m}$ thì ta coi độ chính xác của phép đo là đến $\text{cm}$, nếu nói là $1{,}200\text{ m}$ thì độ chính xác là $\text{mm}$.

Để thuận tiện từ nay về sau ta sẽ dùng kí hiệu $=$ thay cho $\approx$ nhưng vẫn hiểu rằng kí hiệu đó chỉ số đo đúng hoặc gần đúng.

Ví dụ ở các cách viết sau nếu số bên trái là số đúng thì có thể nói (sau khi làm tròn số):
- $7006 = 7000$ chính xác đến $1$ chữ số có nghĩa
- $7006 = 7000$ chính xác đến $2$ chữ số có nghĩa
- $7006 = 7010$ chính xác đến $3$ chữ số có nghĩa
- $7436 = 7000$ chính xác đến $1$ chữ số có nghĩa
- $0{,}00609 = 0{,}006$ chính xác đến $1$ chữ số có nghĩa
- $0{,}00609 = 0{,}0061$ chính xác đến $2$ chữ số có nghĩa
- $6{,}009 = 6{,}01$ chính xác đến $3$ chữ số có nghĩa.

Bạn có thể xem SGK và so sánh với khái niệm chữ số đáng tin.

### 2. Dạng tiêu chuẩn (Standard Form)

Các nhà khoa học thường phải làm việc với các số rất lớn hoặc rất nhỏ. Ví dụ khoảng cách từ sao Bêta đến Trái đất là: $300\,000\,000\,000\,000\text{ km}$. Số này có nhiều cách viết. Chẳng hạn:
- (i) $300 \times 10^{12}\text{ km}$
- (ii) $30 \times 10^{13}\text{ km}$
- (iii) $3 \times 10^{14}\text{ km}$.

Người ta đã thống nhất viết ở dạng tiêu chuẩn là $A \times 10^n$ trong đó $1 \le A < 10$ và $n$ là số nguyên. Trong $3$ cách viết trên thì cách (iii) là đúng ở dạng tiêu chuẩn. Dạng tiêu chuẩn còn gọi là *kí hiệu khoa học* (scientific notation). Dạng viết không có lũy thừa được gọi là *dạng thông thường* (ordinary form).

### 3. Các bài tập áp dụng

**a) Ví dụ 1.** *Tìm giá trị của góc $x$ chính xác đến $3$ chữ số có nghĩa nếu $\sin x = 0{,}45$ và $0 < x < \dfrac{\pi}{2}$.*

*Hướng dẫn giải.* Sử dụng máy tính bỏ túi, ấn `0.45`, `[sin⁻¹]` sẽ có kết quả $0{,}466\,765\,339$. Do yêu cầu chính xác đến $3$ chữ số có nghĩa nên kết quả là $0{,}467\text{ rad}$.

Một số máy tính không có phím `[sin⁻¹]` thì ấn phím `[inv]` trước khi ấn `[sin]`. Đối với máy có DAL thì ấn `[sin⁻¹]` `0.45` `[=]` để có kết quả.

*(Chú ý là trong yêu cầu viết chữ số có nghĩa hay viết kết quả đúng đến bao nhiêu chữ số thập phân vẫn tuân theo nguyên tắc làm tròn "5 lấy 4 bỏ".)*

Chẳng hạn, yêu cầu tìm $x$ nếu $\tan x = 2{,}4$ và $0 < x < \dfrac{\pi}{2}$ với kết quả đúng đến $2$ chữ số thập phân thì từ kết quả trên màn hình $1{,}176\,005\,207$ ta viết là $x = 1{,}18\text{ rad}$.

**b) Ví dụ 2.** *Hai hình tròn có bán kính $16\text{ cm}$ và $4\text{ cm}$ tiếp xúc ngoài nhau và cùng tiếp xúc với đường thẳng $MN$ như hình vẽ. Tìm diện tích được gạch chéo giới hạn giữa hai hình tròn và đường thẳng với kết quả chính xác đến $3$ chữ số có nghĩa.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/figures/tinh-toan-vd2-de.svg' | relative_url }}" alt="Hai hình tròn bán kính 16 cm và 4 cm tiếp xúc ngoài nhau và cùng tiếp xúc đường thẳng MN">
</figure>

*Hướng dẫn giải.* Trước tiên, để thuận tiện cho các bài tính toán diện tích chúng ta làm quen với công thức tính diện tích hình quạt
$$S_q = \frac{1}{2}r^2\alpha.$$
(Kết quả này có được nhờ tỉ lệ thức $\dfrac{S_q}{\pi r^2} = \dfrac{\alpha}{2\pi}$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/figures/tinh-toan-hinh-quat.svg' | relative_url }}" alt="Hình quạt tròn tâm O bán kính r góc ở tâm alpha">
</figure>

Trở lại bài toán, trong quá trình tính các phép tính trung gian do yêu cầu của đề bài ta cần chọn các kết quả với $4$ chữ số có nghĩa.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/figures/tinh-toan-vd2-giai.svg' | relative_url }}" alt="Kẻ IZ vuông góc OM để tính diện tích hình thang OINM và hai hình quạt">
</figure>

Hạ $IZ \perp OM$, ta có $MZ = NI = 4\text{ cm}$, $OZ = 12\text{ cm}$ và $OI = 20\text{ cm}$.

Theo định lí Pitago: $IZ = \sqrt{20^2 - 12^2} = 16\text{ (cm)}$.

Ta có $\sin\widehat{IOZ} = \dfrac{16}{20}$ nên $\text{sđ}\widehat{IOZ} = 0{,}9273\text{ rad}$.

Trong hình thang $OINM$ có $\text{sđ}\widehat{OIN} = \pi - 0{,}9273 = 2{,}214\text{ (rad)}$.

Diện tích hình thang $OINM = \dfrac{1}{2}(MO + NI)IZ = \dfrac{1}{2}(4 + 16)\cdot 16 = 160\text{ (cm}^2\text{)}$.

Diện tích hình quạt $OKM = \dfrac{1}{2}r^2 \cdot \text{sđ}\widehat{IOZ} = \dfrac{1}{2}\cdot 16^2 \cdot 0{,}9273 = 118{,}7\text{ (cm}^2\text{)}$.

Diện tích hình quạt $IKN = \dfrac{1}{2}r^2 \cdot \text{sđ}\widehat{OIN} = \dfrac{1}{2}\cdot 4^2 \cdot 2{,}214 = 17{,}71\text{ (cm}^2\text{)}$.

Do đó diện tích miền gạch chéo là: $160 - 118{,}7 - 17{,}71 = 23{,}59\text{ (cm}^2\text{)}$.

Theo yêu cầu bài toán lấy kết quả là $23{,}6\text{ (cm}^2\text{)}$.

**c) Ví dụ 3.** *Khoảng cách trung bình từ Mặt trăng đến Trái đất là $2{,}56 \times 10^{-3}$ đơn vị thiên văn. Biết rằng một đơn vị thiên văn là $1{,}50 \times 10^8\text{ km}$. Tính khoảng cách trung bình theo km từ Mặt trăng đến Trái đất và viết kết quả ở dạng tiêu chuẩn.*

*Hướng dẫn giải.* Khoảng cách trung bình từ Mặt trăng đến Trái đất tính theo km là:
$$2{,}56 \times 10^{-3} \times 1{,}50 \times 10^8 = 3{,}84 \times 10^5\text{ (km)}.$$

*Chú ý:* Bài này không yêu cầu về độ chính xác của chữ số có nghĩa nên kết quả có thể viết $3{,}840 \times 10^5\text{ km}$. Tuy nhiên, đề bài cho $2$ chữ số thập phân thì ta nên để kết quả có $2$ chữ số thập phân.

Chú ý rằng nếu đề bài không chỉ rõ số chữ số có nghĩa thì với $2$ bài toán lần lượt cho $\pi = 3{,}14$ và $\pi = 3{,}142$ ta lấy kết quả tương ứng sẽ là $2$ và $3$ chữ số thập phân như số $\pi$.

### Bài tập tự luyện

Bây giờ mời các bạn hãy giải các bài tập sau:
1. Biểu diễn các số:
   - (i) $2{,}149$ chính xác đến một chữ số thập phân.
   - (ii) $408$ chính xác đến hai chữ số có nghĩa.
   - (iii) $0{,}0054$ ở dạng tiêu chuẩn.
2. Đổi $486\text{ mm}$ ra $\text{cm}$ chính xác đến hàng đơn vị (đúng đến $\text{cm}$ gần nhất).
3. Ước lượng giá trị của $\dfrac{5{,}96}{2{,}02}$ đến một chữ số có nghĩa.
4. Biểu diễn $\sqrt[3]{0{,}000\,008}$ dưới dạng tiêu chuẩn.
