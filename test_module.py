import unittest
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for testing
from time_series_visualizer import draw_line_plot, draw_bar_plot, draw_box_plot

class TestTimeSeriesVisualizer(unittest.TestCase):

    def test_line_plot_returns_figure(self):
        fig = draw_line_plot()
        self.assertIsNotNone(fig)
        self.assertEqual(type(fig).__name__, 'Figure')

    def test_bar_plot_returns_figure(self):
        fig = draw_bar_plot()
        self.assertIsNotNone(fig)
        self.assertEqual(type(fig).__name__, 'Figure')

    def test_box_plot_returns_figure(self):
        fig = draw_box_plot()
        self.assertIsNotNone(fig)
        self.assertEqual(type(fig).__name__, 'Figure')

    def test_line_plot_has_axes(self):
        fig = draw_line_plot()
        self.assertGreaterEqual(len(fig.axes), 1)

    def test_bar_plot_has_axes(self):
        fig = draw_bar_plot()
        self.assertGreaterEqual(len(fig.axes), 1)

    def test_box_plot_has_two_subplots(self):
        fig = draw_box_plot()
        self.assertEqual(len(fig.axes), 2)

if __name__ == "__main__":
    unittest.main()