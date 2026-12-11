---
layout: thtt_article
title: "Người chơi thông minh & Giải đáp «Bài toán vô nghiệm?» (Số 376)"
slug: "12-sai-lam-o-dau-nguoi-choi-thong-minh"
section: "Sai lầm ở đâu?"
author: "Hoàng Ngọc Tuân, Ngọc Hiển"
issue: 379
month: "01"
year: 2009
magazine_pages: "30"
pages: "30"
lang: vi
permalink: /thtt/379/12-sai-lam-o-dau-nguoi-choi-thong-minh/
---

### Đố vui kì này: Người chơi thông minh

Hãy tưởng tượng bạn đang tham gia trò chơi *«Chiếc nón kì diệu»* trên truyền hình và đứng trước cơ hội nhận một phần quà giá trị nằm trong một trong ba chiếc hộp (hai chiếc còn lại rỗng).

Giả sử bạn đã chọn một chiếc hộp nhưng chưa mở. Người dẫn chương trình (biết rõ hộp nào có quà) mở một chiếc hộp rỗng trong hai chiếc còn lại (nếu cả hai đều rỗng thì mở tùy ý một chiếc), rồi hỏi bạn có muốn đổi sang chiếc hộp còn lại chưa mở hay không. Hỏi nếu bạn đồng ý đổi thì xác suất chọn đúng chiếc hộp có quà là bao nhiêu?

*Lập luận cần xem xét:* Khi người dẫn chương trình bỏ đi $1$ chiếc hộp rỗng thì còn lại $2$ chiếc hộp, nên nếu đổi thì xác suất chọn đúng hộp có quà là $\dfrac{1}{2}$. Bạn có đồng ý với lập luận này không?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/379/photos/12-hop-qua-nguoi-choi.webp' | relative_url }}" alt="Minh họa trò chơi ba chiếc hộp quà">
  <figcaption>Minh họa bài toán «Người chơi thông minh»</figcaption>
</figure>

*Hoàng Ngọc Tuân (Khu Toàn Thắng, xã Lệ Chi, Gia Lâm, Hà Nội)*

---

### Giải đáp: Bài toán vô nghiệm?

*(Đề đăng trên THTT số 376, tháng 10/2008)*

Lời giải của bạn học sinh đăng trên số 376 mắc sai lầm ở lập luận: *«Do $MN$ nhỏ nhất khi và chỉ khi $MN$ là đường vuông góc chung của $AC$ và $A'B$ nên $\overrightarrow{MN}\cdot\overrightarrow{AC} = 0$ và $\overrightarrow{MN}\cdot\overrightarrow{A'B} = 0$»*.

Thực tế, khi $M \in AC$ và $N \in A'B$ chuyển động nhưng bị ràng buộc bởi điều kiện $AM = A'N = t$, độ dài $MN$ đạt giá trị nhỏ nhất chưa hẳn tại vị trí đường vuông góc chung của hai đường thẳng chéo nhau $AC$ và $A'B$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/379/figures/12-giai-dap-376.svg' | relative_url }}" alt="Hình lập phương ABCD.A'B'C'D' gắn hệ trục Oxyz với M trên AC và N trên A'B">
  <figcaption>Hình lập phương gắn hệ trục tọa độ</figcaption>
</figure>

**Lời giải đúng.** Thiết lập biểu thức độ dài theo tham số $t = AM = A'N$:

$$MN^2 = \frac{t^2}{2} + \left(\frac{t}{\sqrt{2}} - a\right)^2 = t^2 - a\sqrt{2}\,t + a^2 = \left(t - \frac{a}{\sqrt{2}}\right)^2 + \frac{a^2}{2} \ge \frac{a^2}{2}.$$

Suy ra $MN \ge \dfrac{a}{\sqrt{2}}$. Đẳng thức xảy ra khi và chỉ khi $t = \dfrac{a}{\sqrt{2}}$, tức $M$ và $N$ lần lượt là trung điểm của $AC$ và $A'B$. Vậy giá trị nhỏ nhất của $MN$ là $\dfrac{a}{\sqrt{2}}$ (khi đó $MN$ tạo với $AC$ và $A'B$ các góc đều bằng $60^\circ$).

*Các bạn giải đúng và chỉ rõ sai lầm:* Lê Đức Tín (Nghệ An), Lê Dương Trường Giang (Quảng Trị), Nguyễn Tấn Hưng (Quảng Ngãi), Lê Phúc Lữ (Bến Tre), Nguyễn Quốc Hưng (An Giang).

*Ngọc Hiển*
