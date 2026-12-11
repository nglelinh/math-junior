---
layout: thtt_article
title: "Ứng dụng đạo hàm để tính giá trị gần đúng"
slug: "05-ung-dung-dao-ham-de-tinh-gia-tri-gan-dung"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Quốc Trình"
issue: 101
month: "3–4"
year: 1978
magazine_pages: "10–11"
lang: vi
permalink: /thtt/101/05-ung-dung-dao-ham-de-tinh-gia-tri-gan-dung/
---

Học vấn đề đạo hàm ở lớp mười, các bạn biết được đạo hàm có nhiều ứng dụng: trong hình học (để lập phương trình tiếp tuyến của đường cong), trong vật lý (để tính vận tốc và gia tốc của các chuyển động, hệ số nở dài của vật, nhiệt dung của vật…), trong đại số (để suy ra sự đồng biến hay sự nghịch biến của hàm số trong khoảng nào đó, để tính giá trị lớn nhất, giá trị nhỏ nhất của một hàm số trên một đoạn, để giải những bài toán của thực tiễn có liên quan đến các giá trị lớn nhất, giá trị nhỏ nhất, để giải một số bất đẳng thức) *(xem Toán học và Tuổi trẻ số 87)*.

Sau đây chúng tôi giới thiệu thêm: ứng dụng của đạo hàm để tính giá trị gần đúng.

Cho hàm số $f(x)$. Đạo hàm $f'(x_0)$ của $f(x)$ tại điểm $x = x_0$ là

$$f'(x_0) = \lim_{\Delta x \to 0} \frac{f(x_0 + \Delta x) - f(x_0)}{\Delta x},$$

trong đó $\Delta x = x - x_0$ là số gia của đối số.

Vậy với $\Delta x$ đủ nhỏ thì

$$f'(x_0) \approx \frac{f(x_0 + \Delta x) - f(x_0)}{\Delta x},$$

hay $f(x_0 + \Delta x) - f(x_0) \approx f'(x_0) \cdot \Delta x$, tức là

$$f(x_0 + \Delta x) \approx f(x_0) + f'(x_0) \cdot \Delta x. \tag{I}$$

Công thức này được dùng để tính giá trị gần đúng của một số biểu thức.

### Ví dụ 1

Tính $f(2{,}001)$ nếu $f(x) = 2x^3 - x^2 + 5x - 6$.

Vận dụng $(I)$ ta có:

$$f(2{,}001) = f(2 + 0{,}001) \approx f(2) + f'(2) \cdot 0{,}001.$$

Ta có $f(2) = 16$, $f'(x) = 6x^2 - 2x + 5$ nên $f'(2) = 25$.

Thay các giá trị này vào $(I)$ ta có:

$$f(2{,}001) \approx 16 + 0{,}025 = 16{,}025.$$

Thường ta còn phải tính gần đúng các biểu thức phức tạp hơn nhiều.

### Ví dụ 2

Tính gần đúng $(0{,}999)^{50}$.

Đặt $f(x) = x^{50}$ với $x = 0{,}999$ và lấy $x_0 = 1$. Thế thì $f(x_0) = 1^{50} = 1$.

Vì $f'(x) = 50 x^{49}$ nên $f'(x_0) = 50 \cdot 1^{49} = 50$.

Vận dụng công thức $(I)$:

$$(0{,}999)^{50} \approx 1 + 50(0{,}999 - 1) = 1 - 0{,}05 = 0{,}95.$$

---

Ta còn phải tính gần đúng cả các căn thức nữa như:

$$\sqrt{4{,}01}, \qquad \sqrt[3]{3}, \qquad \sqrt[4]{3}, \qquad \sqrt[10]{1000}, \quad \text{v.v…}$$

Muốn vậy, trước hết là phải tìm công thức tính gần đúng các căn thức này. Cho hàm số $f(x) = \sqrt[n]{x}$. Với $x \ne 0$ thì

$$f'(x) = \frac{1}{n} x^{\frac{1}{n} - 1} = \frac{\sqrt[n]{x}}{n x},$$

nên $f'(x_0) = \dfrac{\sqrt[n]{x_0}}{n x_0}$. Vận dụng công thức $(I)$ trên thì:

$$\sqrt[n]{x_0 + \Delta x} \approx \sqrt[n]{x_0} + \frac{\sqrt[n]{x_0}}{n x_0} \cdot \Delta x. \tag{II}$$

### Ví dụ 3

Tính gần đúng $\sqrt{4{,}01}$.

Vận dụng công thức $(II)$ thì:

$$\sqrt{4{,}01} = \sqrt{4 + 0{,}01} \approx \sqrt{4} + \frac{\sqrt{4}}{2 \cdot 4} \cdot 0{,}01 = 2{,}0025.$$

*(Thực ra theo phương pháp tính giá trị gần đúng thì giá trị $\sqrt{4{,}01}$ với chín con số sau dấu phẩy là $\sqrt{4{,}01} \approx 2{,}002498440$).*

### Ví dụ 4

Tính gần đúng $\sqrt[3]{3}$.

Ở đây ta phải lưu ý việc phân tích số $3$ thành tổng hai số hạng sao cho khi vận dụng công thức $(II)$, việc tính toán được dễ dàng. Ta phân tích:

$$3 = (1{,}4)^3 + 0{,}256,$$

rồi vận dụng công thức $(II)$:

$$\sqrt[3]{3} = \sqrt[3]{(1{,}4)^3 + 0{,}256} \approx \sqrt[3]{(1{,}4)^3} + \frac{\sqrt[3]{(1{,}4)^3}}{3 \cdot (1{,}4)^3} \cdot 0{,}256 = 1{,}4 + 0{,}0435 = 1{,}4435.$$

Vậy $\sqrt[3]{3} \approx 1{,}4435$.

### Ví dụ 5

Tính gần đúng $\sqrt[4]{3}$.

Tương tự như ở ví dụ 4, ta phải nghĩ cách phân tích số $3$ thành tổng hai số hạng sao cho khi vận dụng công thức $(II)$, việc tính toán được dễ dàng. Ở đây, ta phân tích $3 = (1{,}3)^4 + 0{,}1439$. Vận dụng công thức $(II)$ thì:

$$\sqrt[4]{3} = \sqrt[4]{(1{,}3)^4 + 0{,}1439} \approx \sqrt[4]{(1{,}3)^4} + \frac{\sqrt[4]{(1{,}3)^4}}{4 \cdot (1{,}3)^4} \cdot 0{,}1439 = 1{,}3 + \frac{1{,}3}{4 \cdot (1{,}3)^4} \cdot 0{,}1439 \approx 1{,}316.$$

### Ví dụ 6

Tính gần đúng $\sqrt[10]{1000}$.

Ta biến đổi $1000 = 2^{10} - 24$ để tiện vận dụng công thức $(II)$:

$$\sqrt[10]{1000} = \sqrt[10]{2^{10} - 24} = 2\sqrt[10]{1 - \frac{24}{2^{10}}}.$$

Vận dụng công thức $(II)$ thì:

$$2\sqrt[10]{1 - \frac{24}{2^{10}}} \approx 2\left[\sqrt[10]{1} + \frac{\sqrt[10]{1}}{10 \cdot 1}\left(-\frac{24}{2^{10}}\right)\right] = 2 - \frac{3}{2^6 \cdot 10} \approx 1{,}995.$$

Vậy $\sqrt[10]{1000} \approx 1{,}995$.

### Ví dụ 7

Tìm sai số của đẳng thức gần đúng $\sqrt[7]{130} \approx 2$.

Ở đây ta phải tìm hiệu $\sqrt[7]{130} - 2$. Đặt $f(x) = \sqrt[7]{x}$. Ta biết rằng $\sqrt[7]{128} = 2$. Đó là giá trị của $f(x) = \sqrt[7]{x}$ tại điểm $x_0 = 128$: $f(x_0) = \sqrt[7]{128} = 2$.

Vận dụng công thức $(II)$ ta có:

$$\sqrt[7]{130} = \sqrt[7]{128 + 2} \approx 2 + \frac{2}{7 \cdot 2^7} \cdot (130 - 128) = 2 + \frac{1}{224} \approx 2{,}005.$$

Vậy $\sqrt[7]{130} - 2 \approx 0{,}005$.

## Bài tập tự luyện

Các bạn thử giải tiếp mấy bài toán sau:

**Bài tập 1.** Tính gần đúng các biểu thức:

$$\sqrt[3]{27{,}03};\qquad \sqrt[3]{26{,}7};\qquad \sqrt[5]{32{,}1};\qquad (1{,}002)^{70};\qquad (0{,}996)^{50};\qquad \frac{1}{3 + \sqrt[10]{1000}}.$$

**Bài tập 2.** Tìm sai số của các đẳng thức gần đúng:

$$\sqrt[3]{350} \approx 7;\qquad \sqrt[5]{245} \approx 3;\qquad \frac{1}{5 - (0{,}998)^{200}} \approx \frac{1}{4};\qquad \frac{1}{9 + (1{,}005)^{200}} \approx 0{,}1.$$

> **Sửa lại (Tòa soạn, tr. 11):** Trong số báo 1-1978 ở phần *«Đề ra kỳ này»*, bài 1/100 xin sửa lại $23 : 160$ thành $23 \cdot 160$.
