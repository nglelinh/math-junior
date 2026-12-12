---
layout: thtt_article
title: "Cuộc thi vui: Xuân ra đề, Hè giải đáp (Đáp án đợt 1)"
slug: "18-cuoc-thi-vui-xuan-ra-de-he-giai-dap"
section: "Cuộc thi vui"
author: "THTT"
issue: 337
month: "07"
year: 2005
magazine_pages: "Bìa 4 & tr. 28"
pages: "Bìa 4 & tr. 28"
lang: vi
permalink: /thtt/337/18-cuoc-thi-vui-xuan-ra-de-he-giai-dap/
---

Cuộc thi đã đi được hơn nửa chặng đường. Nhiều bạn gửi bài về làm đúng được hết các câu hỏi. Bài được giải là bài không những đúng mà còn phải hay, ngắn gọn, sáng sủa. Số này chúng tôi đăng đáp án về 3 câu hỏi đợt 1 và danh sách một số bạn có lời giải tốt. Các bạn chờ đọc kết quả cuối cùng của cuộc thi đăng trên THTT số 338 (8.2005). Chúc các bạn may mắn.

Dưới đây là đáp án 3 bài của đợt 1.

## Bài 1

**Cách 1.** Dùng 2 công thức:

$$S = X - 1 + \left[\frac{X - 1}{4}\right] - \left[\frac{X - 1}{100}\right] + \left[\frac{X - 1}{400}\right] + C$$

$$T = S - 7\cdot\left[\frac{S}{7}\right] + 1$$

trong đó: $X$ là năm, $C$ là số thứ tự của ngày cần tính trong năm đó, $T$ là thứ.

Năm 1964 nhuận nên:

$$S = 1963 + \left[\frac{1963}{4}\right] - \left[\frac{1963}{100}\right] + \left[\frac{1963}{400}\right] + 289 = 2727$$

$$T = 2727 - 7\cdot\left[\frac{2727}{7}\right] + 1 = 5.$$

Vậy ngày 15.10.1964 là thứ năm.

**Cách 2** *(Theo Lê Quang Huy, 10 Toán, chuyên Lê Quý Đôn, TP Vũng Tàu)*.

Từ năm 1965 đến năm 2004 có 40 năm gồm 10 năm nhuận và 30 năm không nhuận. Coi ngày 15.10.1964 là số 1 thì ngày 15.4.2005 là số:

$$17 + 30 + 31 + 365 \cdot 30 + 366 \cdot 10 + 31 + 28 + 31 + 15 = 14793$$

mà $14793$ chia $7$ dư $2$ nên ngày 15.10.1964 là thứ năm (lùi 1 so với thứ 6 ngày 15.4.2005).

## Bài 2

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/figures/cuoc-thi-vui-hinh-1-2.svg' | relative_url }}" alt="Hình 1 và Hình 2 — Bảng trượt 4x4 tạo ma phương tổng 30">
  <figcaption>Hình 1 và Hình 2</figcaption>
</figure>

Mỗi quân chuyển vào ô trống kề bên theo 4 hướng được kí hiệu như sau: trái (T), phải (P), lên trên (L), xuống dưới (X). Dưới đây là cách chuyển quân từ hình 1 sang hình 2 thỏa mãn tổng các số theo hàng ngang, theo cột dọc đều bằng $30$:

> 14X, 15X, 10P, 6P, 7L, 8L, 12T, 11X, 15T, 14L, 11P, 15X, 8P, 3P, 4L, 12T, 15T, 8X, 3P, 4P, 12L, 15T, 4X, 7X, 5X, 9T, 6L, 10T, 13X, 6P, 10L, 5P, 9X, 10T, 6T, 13L, 14L, 3P, 8L, 11T.

Chú ý rằng với mỗi ma phương khi đổi chỗ 2 hàng cho nhau (giữ nguyên thứ tự trong hàng) hoặc đổi chỗ 2 cột cho nhau (giữ nguyên thứ tự trong cột) thì lại được một ma phương, do đó có thể chọn ma phương sao cho hai quân ghi cùng một số của ma phương đó và hình 1 khá gần nhau thì theo việc chuyển quân đỡ phức tạp.

Lời giải trên là của bạn *Nguyễn Đình Lai*, 11A3, THPT Thuận Thành 1, **Bắc Ninh**, người lập kỉ lục về số bước chuyển quân ít nhất (40 bước), ít hơn số bước chuyển quân của tác giả bài này (42 bước, giữ nguyên vị trí các số 1, 2, 5, 6 ở hình 1), tiếp theo là cách chuyển của các bạn *Vũ Thị Hồng Hạnh* (Lào Cai, 46 bước), *Đoàn Hồng Quân* (Hà Nội, 48 bước), *Đỗ Xuân Bắc* (Hà Tây, 50 bước),...

## Bài 3

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/figures/cuoc-thi-vui-bai-3.svg' | relative_url }}" alt="Hình vẽ Bài 3 — Khuôn viên tròn bán kính R với bốn hình tròn nhỏ bán kính R/2">
  <figcaption>Hình vẽ Bài 3</figcaption>
</figure>

Gọi $O$ là tâm khuôn viên, $X, Y$ là các tiếp điểm như hình vẽ. $R = 7$.

**Cách 1.** $\widehat{OIX} = \widehat{OIY} = 90^\circ$. Suy ra $Y, I, X$ thẳng hàng. Kí hiệu $S_{vp}$ là diện tích viên phân, $S_q$ là diện tích hình quạt. $S_G = S_{vp(ImY)} + S_{vp(InX)}$ nên $S_G + S_C = S_{vp(YpX)}$.

Diện tích phần định trồng cỏ và trồng hoa bằng 4 lần $S_{vp(YpX)}$ và bằng:

$$S_1 = 4\bigl(S_{q(OXY)} - S_{\triangle OXY}\bigr) = 4\left(\frac{\pi R^2}{4} - \frac{R^2}{2}\right) = 56\ (\text{m}^2).$$

Diện tích lát bê tông là:

$$S_{\text{kviên}} - S_1 = \pi R^2 - 56 = \frac{22}{7} \times 7^2 - 56 = 98\ (\text{m}^2).$$

*(Tiếp trang 28)* Do $56 \times 2 = 112 > 98$ nên không cần chở đất ở nơi khác đến.

**Cách 2.** Đặt $R = 7$ và bán kính hình tròn nhỏ là $r = \dfrac{R}{2}$. Diện tích khuôn viên:

$$S = \pi R^2 = \frac{22}{7} \times 7^2 = 154\ (\text{m}^2).$$

$$S_{vp(OtI)} = \frac{\pi r^2}{4} - \frac{r^2}{2} = \frac{r^2}{2}\left(\frac{\pi}{2} - 1\right) = 3{,}5\ (\text{m}^2).$$

Diện tích lát bê tông trong một vòng tròn nhỏ là $\pi r^2 - 4 \times 3{,}5 = \dfrac{49}{2}\ (\text{m}^2)$. Vậy diện tích cần lát bê tông là:

$$4 \times \frac{49}{2} = 98\ (\text{m}^2).$$

Diện tích trồng cỏ và hoa là $154 - 98 = 56\ (\text{m}^2)$. Lượng đất này đủ rải được diện tích $56 \times 2 = 112\ (\text{m}^2)$. Vì $112 > 98$ nên không cần chở thêm đất đến.

Các bạn giành được điểm cao trong bài giải đợt 1 là: *Phan Trọng Tiệp* (Tuyên Quang), *Trần Thị Thu Huyền* (Nam Định), *Phan Phước Định* (Quảng Trị), *Trần Đức Vượng* (Thái Nguyên) và một số bạn khác.

*THTT*
