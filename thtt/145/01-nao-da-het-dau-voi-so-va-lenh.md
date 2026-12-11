---
layout: thtt_article
title: "Nào đã hết đâu với số và lệnh"
slug: "01-nao-da-het-dau-voi-so-va-lenh"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Nguyễn Cảnh Toàn"
issue: 145
month: "9–10"
year: 1985
magazine_pages: "1–2"
lang: vi
permalink: /thtt/145/01-nao-da-het-dau-voi-so-va-lenh/
---

Trong báo *Toán học và Tuổi trẻ* số 4/1985 ta đã biểu diễn một vectơ $\overrightarrow{OM}$ có tọa độ $a, b$ (hình 1) dưới dạng $\overrightarrow{OM} = a\vec{u} + b\vec{v} = a\vec{u} + bi\vec{u}$ ($\vec{u}, \vec{v}$ là vectơ đơn vị trên các trục), với $i$ là lệnh «quay $90^\circ$ ngược chiều kim đồng hồ». Nhưng chúng ta còn có thể coi $\vec{v}$ là đối xứng của $\vec{u}$ qua phân giác thứ nhất. Vậy có thể viết: $\vec{v} = e\vec{u}$, trong đó $e$ là lệnh: «lấy hình đối xứng qua phân giác thứ nhất». Vậy:

$$\overrightarrow{OM} = a\vec{u} + be\vec{u} = (a + be)\vec{u}.$$

Cũng như trong trường hợp viết $\overrightarrow{OM} = (a + bi)\vec{u}$, ta có định nghĩa sau đây:

**Định nghĩa:** Ứng với mỗi lệnh dạng $a + be$, ta nói rằng ta có một *số đôi* $a + be$.

Hai số đôi sẽ gọi là bằng nhau nếu các lệnh tương ứng là như nhau. Từ đó suy ra dễ dàng $a + be = c + de$ khi và chỉ khi $a = c$ và $b = d$.

**Chú ý:** Nếu ta viết các lệnh $a, b, e$ dưới các dạng $\begin{pmatrix} a & 0 \\ 0 & a \end{pmatrix}$, $\begin{pmatrix} b & 0 \\ 0 & b \end{pmatrix}$, $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ thì lệnh $a + be$ có dạng $\begin{pmatrix} a & b \\ b & a \end{pmatrix}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/145/figures/fig-01-so-doi-hinh-1.svg' | relative_url }}" alt="Hình 1: Biểu diễn vectơ OM qua các vectơ đơn vị u, v và phân giác thứ nhất">
  <figcaption>Hình 1</figcaption>
</figure>

Để nghiên cứu phép cộng và phép nhân đối với các số đôi, ta cũng sẽ quay về các lệnh tương ứng và cũng sẽ thấy rằng ở đây ta cũng có các tính chất quen thuộc của phép cộng và phép nhân đối với các số thực. Tuy nhiên, ở đây khác với trường hợp các số phức, ta có các ước của không.

Ta sẽ ký hiệu $e_+$ là số đôi $\dfrac{1 + e}{2}$ và $e_-$ là số đôi $\dfrac{1 - e}{2}$. Ta thấy ngay rằng $e_+$ và $e_-$ đều là ước của không:

$$e_+ \cdot e_- = \frac{1 + e}{2} \times \frac{1 - e}{2} = \frac{1 - e^2}{4} = \frac{1 - 1}{4} = 0.$$

$e_+$ và $e_-$ lại là những phần tử lũy đẳng nữa:

$$e_+^2 = \left(\frac{1 + e}{2}\right)^2 = \frac{1 + e^2 + 2e}{4} = \frac{1 + 1 + 2e}{4} = \frac{1 + e}{2} = e_+,$$

từ đó suy ra $e_+^n = e_+$ với mọi $n$ nguyên dương. Tương tự như vậy, ta có $e_-^n = e_-$ với mọi $n$ nguyên dương. Chắc các bạn nóng lòng muốn biết $e_+$ và $e_-$ là những lệnh gì mà kỳ lạ vậy. Cũng chả có gì lạ lắm đâu: Ta hãy áp dụng lệnh $e_+$ vào một vectơ $\vec{m}$ nào đó:

$$e_+ \cdot \vec{m} = \frac{1 + e}{2}\vec{m} = \frac{1}{2}\left(\vec{m} + e\vec{m}\right).$$

$e\vec{m}$ là đối xứng của $\vec{m}$ qua phân giác thứ nhất; vậy $\vec{m} + e\vec{m}$ là một vectơ nằm trên phân giác thứ nhất (hình 2) và $\dfrac{1}{2}\left(\vec{m} + e\vec{m}\right)$ đúng là hình chiếu vuông góc của $\vec{m}$ xuống phân giác thứ nhất. Vậy $e_+$ là lệnh: «Chiếu xuống phân giác thứ nhất». Tương tự như vậy, $e_-$ là lệnh: «Chiếu xuống phân giác thứ hai».

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/145/figures/fig-02-so-doi-hinh-2.svg' | relative_url }}" alt="Hình 2: Hình chiếu vuông góc của vectơ m xuống phân giác thứ nhất nhờ tổng m + em">
  <figcaption>Hình 2</figcaption>
</figure>

Vì $e_+$ và $e_-$ có những tính chất đặc biệt như vậy, nên ta nghĩ đến việc diễn tả các số đôi theo $e_+$ và $e_-$.

$$a + be = xe_+ + ye_- = x \cdot \frac{1 + e}{2} + y \cdot \frac{1 - e}{2} = \frac{x + y}{2} + \frac{x - y}{2}e.$$

Vậy $\begin{cases} x + y = 2a \\ x - y = 2b \end{cases}$, do đó $x = a + b$, $y = a - b$.

Như vậy, hai hình thức biểu diễn cùng một số đôi $a + be$ và $xe_+ + ye_-$ bao giờ cũng có thể chuyển đổi lẫn nhau theo quy tắc:

$$\begin{cases} x = a + b, & y = a - b, \\ a = (x + y)/2, & b = (x - y)/2. \end{cases}$$

Nếu biểu diễn dưới dạng $xe_+ + ye_-$ thì nhờ $e_+ \cdot e_- = 0$ và $e_+^2 = e_+$, $e_-^2 = e_-$ nên mọi phép tính trên các số đôi trở nên hết sức đơn giản:

$$(xe_+ + ye_-) + (ue_+ + ve_-) = (x + u)e_+ + (y + v)e_-,$$

$$(xe_+ + ye_-)(ue_+ + ve_-) = xue_+ + yve_-.$$

Nếu $ue_+ + ve_-$ khác không và khác ước của không thì

$$(xe_+ + ye_-)/(ue_+ + ve_-) = \frac{x}{u}e_+ + \frac{y}{v}e_-.$$

Nói tóm lại, những phép tính quen thuộc trên hai số đôi đều quay về thành hai phép tính tương ứng trên hai cặp số thực biểu diễn hai số đôi đã cho theo $e_+$ và $e_-$. Chính danh từ *số đôi* là từ đây mà ra.

Các số đôi có ích lợi gì? Chắc các bạn còn nhớ đến hình học giả Ơclit (báo *Toán học và Tuổi trẻ* số 1-1984) trong đó bình phương độ dài của một vectơ có tọa độ Đề các (vuông góc) là $a, b$ thì bằng $a^2 - b^2$. Ở đây nếu ta có hai số đôi $a + be$ và $a - be$ (hai số đôi như vậy sẽ gọi là liên hợp) thì:

$$(a + be)(a - be) = a^2 - b^2.$$

*(Bản in gốc ghi $(ae_+ + be_-)(ae_+ - be_-) = a^2 - b^2$; viết chính xác theo cơ sở $1, e$ là $(a + be)(a - be) = a^2 - b^2e^2 = a^2 - b^2$.)*

Chính vì vậy mà số đôi được dùng một cách thuận lợi trong việc nghiên cứu hình học giả Ơclit, nhưng xin miễn đi quá xa, dành lại cho các bạn một sự háo hức muốn tìm hiểu.

Các bạn thấy không, chỉ có việc nhìn các số thực là những lệnh mà chúng ta đã thấy mở ra bao nhiêu chân trời mới. Nhưng xin hãy tạm hạ màn sau bốn hồi diễn.
