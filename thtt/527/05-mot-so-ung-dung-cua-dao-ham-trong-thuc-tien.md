---
layout: thtt_article
title: "Một số ứng dụng của đạo hàm trong thực tiễn"
slug: "05-mot-so-ung-dung-cua-dao-ham-trong-thuc-tien"
section: "Toán học và đời sống"
author: "Lê Hồ Quý"
issue: 527
month: 5
year: 2021
magazine_pages: "16–20"
pages: "16–20"
lang: vi
permalink: /thtt/527/05-mot-so-ung-dung-cua-dao-ham-trong-thuc-tien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/photos/sec-toan-hoc-doi-song.webp' | relative_url }}" alt="Chuyên mục Toán học và đời sống">
</figure>

*LÊ HỒ QUÝ (GV THPT Lê Lợi, Kon Tum)*

## I. Ứng dụng của đạo hàm trong Vật lý

Trong Vật lý và Kỹ thuật nhiều vấn đề khác nhau có thể gặp phải đòi hỏi chúng ta phải ứng dụng toán tối ưu. Trong những bài toán như vậy, người ta thường phải tối ưu một số đại lượng vật lý như quãng đường, vận tốc, thời gian, khối lượng, gia tốc, lực, cường độ dòng điện, độ rọi, ...

Các phương trình ràng buộc có thể tuân theo các định luật và công thức vật lý. Phương pháp chung để giải quyết các vấn đề tối ưu hóa vẫn giữ nguyên. Phương pháp này được mô tả trên các trang mạng hoặc tài liệu về các vấn đề tối ưu hóa trong Hình học phẳng.

**Thí dụ 1.** *Một bóng đèn được treo phía trên theo phương thẳng đứng so với tâm của một cái bàn tròn. Với độ cao nào thì mép bàn được chiếu rọi tốt nhất?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-05-1.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1 — Bóng đèn treo phía trên bàn tròn">
  <figcaption>Hình vẽ Thí dụ 1</figcaption>
</figure>

**Lời giải.** Ta ký hiệu $R$ là bán kính của mặt bàn, $h$ là độ cao treo bóng đèn so với mặt bàn, $L$ là khoảng cách từ bóng đèn đến mép bàn, $I$ là cường độ sáng, $\alpha$ là góc giữa đường thẳng $L$ và pháp tuyến của mặt bàn. Độ rọi ở mép bàn được xác định bởi công thức $E = \dfrac{I}{L^2}\cos\alpha$.

Từ $L^2 = h^2 + R^2$ và $\cos\alpha = \dfrac{h}{L} = \dfrac{h}{\sqrt{h^2 + R^2}}$, độ rọi $E$ có thể được viết dưới dạng hàm $E(h)$:
$$E = E(h) = \frac{I}{h^2 + R^2}\cdot\frac{h}{\sqrt{h^2 + R^2}} = \frac{Ih}{(h^2 + R^2)^{\frac{3}{2}}}.$$

Tính đạo hàm:
$$E'(h) = \left(\frac{Ih}{(h^2 + R^2)^{\frac{3}{2}}}\right)' = I \cdot \frac{h^2 + R^2 - 3h^2}{(h^2 + R^2)^{\frac{5}{2}}} = \frac{I(R^2 - 2h^2)}{(h^2 + R^2)^{\frac{5}{2}}}.$$

Tìm nghiệm của đạo hàm:
$$E'(h) = 0 \Rightarrow \frac{I(R^2 - 2h^2)}{(h^2 + R^2)^{\frac{5}{2}}} = 0 \Rightarrow \begin{cases} R^2 - 2h^2 = 0 \\ h^2 + R^2 \ne 0 \end{cases} \Rightarrow h^2 = \frac{R^2}{2} \Rightarrow h = \frac{R}{\sqrt{2}}.$$

Khi đi qua điểm $h = \dfrac{R}{\sqrt{2}}$ đạo hàm đổi dấu từ dương sang âm. Do đó, điểm này là điểm cực đại. Độ chiếu rọi cực đại là:
$$E_{\max} = \frac{I\dfrac{R}{\sqrt{2}}}{\left(\dfrac{R^2}{2} + R^2\right)^{\frac{3}{2}}} = \frac{IR}{\sqrt{2}\left(\dfrac{3}{2}R^2\right)^{\frac{3}{2}}} = \frac{2^{\frac{3}{2}} IR}{2^{\frac{1}{2}} \cdot 3^{\frac{3}{2}} R^3} = \frac{2I}{3^{\frac{3}{2}} R^2} = \frac{2I}{\sqrt{27}R^2}.$$

**Thí dụ 2.** *Một bình chứa đầy chất lỏng có chiều cao $h$ nằm trên mặt phẳng nằm ngang. Bình có một lỗ mở bên, qua đó chất lỏng có thể chảy ra ngoài. Tại vị trí nào của lỗ mở thì tia chất lỏng bắn ra xa nhất?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-05-2.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2 — Bình chứa chất lỏng và tia chất lỏng bắn ra">
  <figcaption>Hình vẽ Thí dụ 2</figcaption>
</figure>

**Lời giải.** Giả sử rằng tốc độ dòng chảy của chất lỏng qua lỗ được mô tả bởi Định luật Torricelli: $v = \sqrt{2g(h - x)}$, trong đó $x$ là chiều cao của lỗ so với bề mặt nằm ngang, $h - x$ là độ sâu của cột chất lỏng tính đến lỗ mở, $g$ là gia tốc trọng trường.

Tính tầm bay xa $y$ giả sử rằng chuyển động của chất lỏng được mô tả bằng các phương trình giống như chuyển động của một chất điểm. Trong trường hợp này, thời gian mà chất lỏng chảy ra từ lỗ mở đến bề mặt đất được cho bằng $t = \sqrt{\dfrac{2x}{g}}$, và tầm bay xa là $y = vt = v\sqrt{\dfrac{2x}{g}}$.

Thay biểu thức cho vận tốc $v$ từ Định luật Torricelli:
$$y = y(x) = \sqrt{2g(h - x)}\sqrt{\frac{2x}{g}} = 2\sqrt{\frac{gx(h - x)}{g}} = 2\sqrt{hx - x^2}.$$

Ta thu được một biểu thức cho tầm bay xa $y$ phụ thuộc vào độ cao của lỗ mở $x$. Ta khảo sát hàm cho các điểm cực trị:
$$y'(x) = \left(2\sqrt{hx - x^2}\right)' = 2\cdot\frac{1}{2\sqrt{hx - x^2}}\cdot(hx - x^2)' = \frac{h - 2x}{\sqrt{hx - x^2}} = 0 \Rightarrow \begin{cases} h - 2x = 0 \\ h - x \ne 0 \end{cases} \Rightarrow x = \frac{h}{2}.$$

Rõ ràng đây là một điểm cực đại, vì khi đi qua giá trị này, đạo hàm đổi dấu từ dương sang âm. Vì vậy, lỗ mở cho chất lỏng chảy phải được đặt chính xác ở giữa cột chất lỏng. Trong trường hợp này, tia chất lỏng bắn ra xa nhất và bằng chiều cao của cột chất lỏng:
$$y_{\max} = 2\sqrt{h\cdot\frac{h}{2} - \left(\frac{h}{2}\right)^2} = 2\sqrt{\frac{h^2}{2} - \frac{h^2}{4}} = 2\sqrt{\frac{h^2}{4}} = \frac{2h}{2} = h.$$

**Thí dụ 3.** *Một du khách muốn băng qua một cái hồ hình tròn từ điểm $A$ đến điểm $B$. Điều này có thể được thực hiện bằng cách chèo thuyền hoặc đi bộ dọc theo đường bờ hồ. Xác định đường đi nhanh nhất, nếu vận tốc thuyền là $u$ và vận tốc đi bộ là $v$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-05-3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3 — Băng qua hồ hình tròn từ A đến B">
  <figcaption>Hình vẽ Thí dụ 3</figcaption>
</figure>

**Lời giải.** Giả sử bán kính của hồ là $R$. Hãy xem xét một tuyến đường kết hợp tùy ý khi một phần của con đường chạy ngang qua hồ và phần còn lại dọc theo bờ hồ. Quãng đường chuyển động được xác định bởi góc nội tiếp $\alpha = \widehat{CAB}$.

Góc ở tâm $\widehat{COB} = 2\alpha$. Chiều dài của phần con đường băng qua hồ là $AC = 2AD = 2R\cos\alpha$, và chiều dài của phần con đường dọc theo bờ hồ là $\lvert CB \rvert = 2\alpha R$, ở đây góc $\alpha$ được đo bằng radian và thay đổi trong miền $0 \le \alpha \le \dfrac{\pi}{2}$. Khi đó tổng thời gian của chuyển động là:
$$t = t(\alpha) = \frac{AC}{u} + \frac{CB}{v} = \frac{2R\cos\alpha}{u} + \frac{2\alpha R}{v} = 2R\left(\frac{\cos\alpha}{u} + \frac{\alpha}{v}\right).$$

Lấy đạo hàm, ta có:
$$t'(\alpha) = \left[2R\left(\frac{\cos\alpha}{u} + \frac{\alpha}{v}\right)\right]' = 2R\left(-\frac{\sin\alpha}{u} + \frac{1}{v}\right) = 2R\left(\frac{1}{v} - \frac{\sin\alpha}{u}\right).$$

Đạo hàm bằng $0$ khi $\dfrac{1}{v} - \dfrac{\sin\alpha}{u} = 0 \Rightarrow \sin\alpha = \dfrac{u}{v} \Rightarrow \alpha = \arcsin\dfrac{u}{v}$.

Ta tìm cực trị bằng cách sử dụng đạo hàm cấp 2:
$$t''(\alpha) = \left[2R\left(\frac{1}{v} - \frac{\sin\alpha}{u}\right)\right]' = -\frac{2R\cos\alpha}{u} < 0.$$

Vì đạo hàm cấp 2 luôn âm với $0 \le \alpha \le \dfrac{\pi}{2}$, nên điểm trên là điểm cực đại của hàm $t(\alpha)$, không thỏa mãn. Rõ ràng hàm $t(\alpha)$ là hàm lõm trong khoảng $\left(0; \dfrac{\pi}{2}\right)$ và do đó, đạt giá trị cực tiểu tại một trong các điểm mút của khoảng. Tính các giá trị của $t(\alpha)$ tại $\alpha = 0$ và $\alpha = \dfrac{\pi}{2}$:
$$t(0) = 2R\left(\frac{\cos 0}{u} + \frac{0}{v}\right) = \frac{2R}{u},\qquad t\left(\frac{\pi}{2}\right) = 2R\left(\frac{\cos\frac{\pi}{2}}{u} + \frac{\pi}{2v}\right) = \frac{\pi R}{v}.$$

Trường hợp $\alpha = 0$ ứng với chuyển động trên mặt nước dọc theo đường thẳng $AOB$, và trường hợp $\alpha = \dfrac{\pi}{2}$ mô tả chuyển động đi bộ dọc theo hình bán nguyệt $ACB$. Tùy chọn nào trong số các tùy chọn này có thời gian ít nhất phụ thuộc vào mối quan hệ giữa các vận tốc $u$ và $v$.

Nếu $\dfrac{u}{v} > \dfrac{2}{\pi}$, thì chèo thuyền (với vận tốc $u$) sẽ mất ít thời gian hơn so với đi bộ trên mặt đất (với tốc độ $v$). Và ngược lại, nếu $\dfrac{u}{v} < \dfrac{2}{\pi}$, sự di chuyển dọc theo đường bờ hồ sẽ nhanh hơn. Trong trường hợp các tỷ lệ này bằng nhau, cả hai tuyến về thời gian trôi qua sẽ tương đương nhau.

## II. Ứng dụng của đạo hàm trong Kinh tế

Trong kinh doanh và kinh tế rất nhiều vấn đề đòi hỏi chúng ta phải ứng dụng toán tối ưu. Ví dụ, trong bất kỳ hoạt động kinh doanh sản xuất nào, lợi nhuận có thể được biểu thị dưới dạng hàm số của số lượng sản phẩm bán ra. Chúng ta có thể tối đa hóa lợi nhuận đơn giản bằng cách tìm giá trị cực đại của hàm đó. Những vấn đề như vậy có thể được giải quyết bằng cách sử dụng phép tính vi phân.

**Thí dụ 4.** *Một công ty sản xuất và bán $1000$ sản phẩm mỗi tháng với giá $2000$ đô la. Công ty nhận thấy rằng cứ mỗi $50$ đô la khấu trừ trên sản phẩm, công ty có thể bán thêm $50$ sản phẩm mỗi tháng. Xác định mức giá mà tại đó công ty đạt doanh thu tối đa và tính giá trị tối đa này.*

**Lời giải.** Gọi $x$ là số lần khấu trừ của $50$ đô la từ giá cơ sở $2000$ đô la. Theo đó, đơn giá (nếu bán nhiều hơn $1000$ sản phẩm mỗi tháng) là $2000 - 50x$. Tổng lượng sản phẩm đã bán trong tháng là $1000 + 50x$ sản phẩm. Như vậy, tổng doanh thu được mô tả bằng biểu thức:
$$R(x) = (2000 - 50x)(1000 + 50x) = 2000000 - 50000x + 100000x - 2500x^2 = -2500x^2 + 50000x + 2000000 \text{ (đô la)}.$$

Lấy đạo hàm của hàm $R(x)$, chúng ta tìm được điểm cực trị:
$$R'(x) = (-2500x^2 + 50000x + 2000000)' = -5000x + 50000;$$
$$R'(x) = 0 \Rightarrow -5000x + 50000 = 0 \Rightarrow x = \frac{50000}{5000} = 10.$$

Lưu ý rằng đạo hàm cấp hai của hàm $R(x)$ là đại lượng âm: $R''(x) = (-5000x + 50000)' = -5000 < 0$. Vì thế, $x = 10$ là điểm cực đại. Do đó, doanh thu tối đa khi số lần khấu trừ là $x = 10$. Đơn giá trong trường hợp này là $2000 - 50 \cdot 10 = 1500$ (đô la), và doanh số bán hàng mỗi tháng là $1000 + 50 \cdot 10 = 1500$ (sản phẩm). Theo đó, doanh thu tối đa của công ty là:
$$R_{\max} = 1500 \cdot 1500 = 2.250.000 \text{ (đô la)}.$$

**Thí dụ 5.** *Khi một con tàu ra khơi, chi phí nhiên liệu tỷ lệ với bình phương tốc độ (dặm/giờ) của nó. Bên cạnh đó, còn có chi phí cố định (phần chi phí không phụ thuộc vào tốc độ) bằng $p$ (đô la/giờ). Ở tốc độ nào thì tổng chi phí trên một dặm sẽ là thấp nhất?*

**Lời giải.** Theo mô tả vấn đề, chi phí biến đổi (phần chi phí phụ thuộc vào tốc độ) được biểu thị như sau: $q = kv^2$, ở đây $k$ là một hệ số tương xứng. Như vậy, tổng chi phí mỗi giờ được biểu thị bằng công thức: $C = p + q = p + kv^2$.

Trong một giờ, tàu đi được quãng đường bằng $v$ (dặm). Do đó, chi phí mỗi dặm được xác định bởi:
$$C_1 = C_1(v) = \frac{C}{v} = \frac{p + kv^2}{v} = \frac{p}{v} + kv.$$

Như vậy, chi phí mỗi dặm là một hàm của tốc độ $v$. Chúng ta cần tìm các giá trị cực trị của nó:
$$C_1'(v) = \left(\frac{p}{v} + kv\right)' = -\frac{p}{v^2} + k = \frac{kv^2 - p}{v^2};$$
$$C_1'(v) = 0 \Rightarrow \frac{kv^2 - p}{v^2} = 0 \Rightarrow \begin{cases} kv^2 - p = 0 \\ v^2 \ne 0 \end{cases} \Rightarrow v = \sqrt{\frac{p}{k}}.$$

Với giá trị này của $v$, hàm số $C_1(v)$ đạt cực tiểu khi đạo hàm đổi dấu từ âm sang dương khi đi qua điểm này. Do đó, ở tốc độ này, chi phí cho mỗi dặm sẽ là thấp nhất. Giá trị cực tiểu của chi phí mỗi dặm bằng:
$$C_1 = \frac{p}{v} + kv = p : \sqrt{\frac{p}{k}} + k\sqrt{\frac{p}{k}} = 2\sqrt{kp}.$$

**Thí dụ 6.** *Hai thành phố $A$ và $B$ cách nhau $a$ dặm và được nối với nhau bằng một tuyến đường sắt. Để có thể vận chuyển hàng hóa từ thành phố $A$ đến thành phố $C$ cách tuyến đường sắt $b$ dặm thì cần phải xây dựng một đường cao tốc tiếp giáp với tuyến đường sắt và đi đến $C$ (hình vẽ). Tìm điểm $S$ trên đường sắt mà tại đó đường cao tốc nên được xây dựng để việc vận chuyển hàng hóa tiết kiệm chi phí nhất. Biết chi phí vận chuyển là $p$ đô la mỗi tấn/dặm bằng đường sắt và $q$ đô la mỗi tấn/dặm bằng xe tải.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-05-4.svg' | relative_url }}" alt="Hình vẽ Thí dụ 6 — Tuyến đường sắt AB và đường cao tốc SC">
  <figcaption>Hình vẽ Thí dụ 6</figcaption>
</figure>

**Lời giải.** Gọi $x$ là khoảng cách từ thành phố $A$ đến điểm phân nhánh $S$ vào đường cao tốc $SC$. Khi đó, chi phí vận chuyển cho $1$ tấn hàng hóa trên đường sắt $AS$ là $px$. Áp dụng định lý Pythagore, ta có chiều dài của đoạn đường cao tốc $SC$ là $SC = \sqrt{(a - x)^2 + b^2}$. Theo đó, chi phí vận chuyển trên đoạn đường cao tốc $SC$ bằng $q\sqrt{(a - x)^2 + b^2}$.

Do đó, tổng chi phí vận chuyển cho $1$ tấn hàng hóa từ điểm $A$ đến điểm $C$ được mô tả bởi hàm:
$$Q = Q(x) = px + q\sqrt{(a - x)^2 + b^2}.$$

Để khảo sát các giá trị cực trị của hàm $Q(x)$, chúng ta tìm đạo hàm của nó:
$$Q'(x) = \left(px + q\sqrt{(a - x)^2 + b^2}\right)' = p + \frac{q\cdot(-2)(a - x)}{2\sqrt{(a - x)^2 + b^2}} = p - \frac{q(a - x)}{\sqrt{(a - x)^2 + b^2}}.$$

Cho đạo hàm bằng $0$, chúng ta xác định giá trị của điểm tới hạn $x$:
$$Q'(x) = 0 \Rightarrow p - \frac{q(a - x)}{\sqrt{(a - x)^2 + b^2}} = 0 \Rightarrow p\sqrt{(a - x)^2 + b^2} = q(a - x)$$
$$\Rightarrow p^2(a - x)^2 + p^2 b^2 = q^2(a - x)^2 \Rightarrow (q^2 - p^2)(a - x)^2 = p^2 b^2 \Rightarrow a - x = \frac{pb}{\sqrt{q^2 - p^2}}$$
$$\Rightarrow x = a - \frac{pb}{\sqrt{q^2 - p^2}} = a - \frac{b}{\sqrt{\left(\dfrac{q}{p}\right)^2 - 1}}.$$

Hãy xét xem dấu của đạo hàm tại điểm tới hạn thay đổi như thế nào. Trong biểu thức của đạo hàm $Q'(x) = p - \dfrac{q(a - x)}{\sqrt{(a - x)^2 + b^2}}$, tử số của phân số tăng nhanh hơn mẫu số khi tăng hoặc giảm $x$. Do đó, đạo hàm sẽ âm ở vùng lân cận bên trái và dương ở vùng lân cận bên phải của điểm tới hạn. Do đó, điểm này tương ứng với điểm cực tiểu của hàm $Q(x)$.

Lưu ý rằng lời giải chỉ hợp lý nếu $q > p$, tức là khi chi phí vận chuyển hàng hóa bằng xe tải vượt quá chi phí vận chuyển bằng đường sắt. Tuy nhiên, điều kiện này không phải là ràng buộc duy nhất đối với các giá trị có thể có của $p$ và $q$. Để xác định miền giá trị của $\dfrac{q}{p}$, chúng ta cần xét hai trường hợp:

- **TH1:** Nếu $x = 0$, ta có:
$$a - \frac{b}{\sqrt{\left(\dfrac{q}{p}\right)^2 - 1}} = 0 \Rightarrow a\sqrt{\left(\frac{q}{p}\right)^2 - 1} = b \Rightarrow \left(\frac{q}{p}\right)^2 - 1 = \left(\frac{b}{a}\right)^2 \Rightarrow \frac{q}{p} = \sqrt{\left(\frac{b}{a}\right)^2 + 1}.$$
Tỷ số chi phí vận chuyển $\dfrac{q}{p}$ này là nhỏ nhất có thể. Với giá trị này của $\dfrac{q}{p}$, cần phải xây dựng đường cao tốc dọc theo đường chéo $AC$.

- **TH2:** Nếu $x = a$, ta có:
$$a - \frac{b}{\sqrt{\left(\dfrac{q}{p}\right)^2 - 1}} = a \Rightarrow \frac{q}{p} \to \infty.$$
Ở đây, tỷ số $\dfrac{q}{p}$ dần đến vô cùng. Rõ ràng là trong thực tế, tỷ số này là hữu hạn, tức là điểm phân nhánh tối ưu sẽ luôn nằm trong nửa khoảng $0 \le x < a$.

## Bài tập

**Bài 1.** Một vận động viên trượt tuyết sau khi trượt trên đoạn đường dốc có độ cao $H$ so với mặt đất và trượt ra khỏi đường trượt tuyết theo phương ngang (như hình vẽ). Cho ma sát không đáng kể. Tìm độ cao $h$ của đường trượt mà vận động viên trượt tuyết bay được xa nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-05-5.svg' | relative_url }}" alt="Hình vẽ Bài tập 1 — Vận động viên trượt tuyết">
  <figcaption>Hình vẽ Bài tập 1</figcaption>
</figure>

**Bài 2.** Tìm vận tốc ban đầu nhỏ nhất của nút chai rượu sâm banh để khi ta mở chai rượu, cái nút bay theo phương ngang một khoảng $L\ (\text{m})$ (như hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-05-6.svg' | relative_url }}" alt="Hình vẽ Bài tập 2 — Nút chai rượu sâm banh bay theo phương ngang">
  <figcaption>Hình vẽ Bài tập 2</figcaption>
</figure>

**Bài 3.** Độ chịu lực của một cái dầm hình chữ nhật tỷ lệ thuận với tích của chiều rộng $w$ và bình phương chiều sâu $d$ của nó. Tính chiều rộng và chiều sâu của dầm có độ chịu lực nhất mà ta có thể có được khi cắt từ một hình trụ có bán kính $R$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-05-7.svg' | relative_url }}" alt="Hình vẽ Bài tập 3 — Dầm hình chữ nhật cắt từ hình trụ bán kính R">
  <figcaption>Hình vẽ Bài tập 3</figcaption>
</figure>

**Bài 4.** Một nhà sản xuất bảng điều khiển trò chơi xác định rằng để bán được $x$ bộ, giá mỗi bộ (tính bằng đô la) được xác định theo hàm cầu ngược sau: $p(x) = 500 - 0{,}1x$ (đô la/bộ). Nhà sản xuất cũng xác định rằng chi phí phụ thuộc vào khối lượng sản xuất và bao gồm chi phí cố định $100.000$ (đô la) và chi phí biến đổi $100x$, đó là $C(x) = 100000 + 100x$. Tính giá mỗi bộ để thu được lợi nhuận tối đa?

**Bài 5.** Một cửa hàng bán bánh nướng với giá $5$ đô la mỗi chiếc. Hàm chi phí hàng ngày có dạng $C(x) = x + 10 + 0{,}01x^2$, trong đó $x$ là số lượng bánh nướng bán ra trong một ngày thông thường. Tìm giá trị của $x$ để lợi nhuận hàng ngày là tối đa.

**Bài 6.** Một Quốc gia sử dụng hệ thống thuế lũy tiến. Lượng thuế bao gồm một phần tuyến tính tỷ lệ với thu nhập và một phần phi tuyến phụ thuộc vào thu nhập theo lũy thừa. Tổng số tiền thuế được xác định theo công thức $T(W) = aW + (bW + c)^p$, trong đó $W$ là thu nhập; $p$ là số mũ, $a, b, c$ là các số dương. Ở mức thu nhập nào thì thuế suất sẽ thấp nhất?

### Đáp số

- **Bài 1.** $h = \dfrac{H}{2}$.
- **Bài 2.** $v_0 = \sqrt{Lg}$.
- **Bài 3.** $w = 2R\sqrt{\dfrac{1}{3}},\ d = 2R\sqrt{\dfrac{2}{3}}$.
- **Bài 4.** $p(2000) = 300$ (đô la/bộ).
- **Bài 5.** $x = 200$.
- **Bài 6.** $w = \dfrac{c}{p - b}$.
