/**************************************************************************/
/*  test_slider.cpp                                                       */
/**************************************************************************/
/*                         This file is part of:                          */
/*                             GODOT ENGINE                               */
/*                        https://godotengine.org                         */
/**************************************************************************/
/* Copyright (c) 2014-present Godot Engine contributors (see AUTHORS.md). */
/* Copyright (c) 2007-2014 Juan Linietsky, Ariel Manzur.                  */
/*                                                                        */
/* Permission is hereby granted, free of charge, to any person obtaining  */
/* a copy of this software and associated documentation files (the        */
/* "Software"), to deal in the Software without restriction, including    */
/* without limitation the rights to use, copy, modify, merge, publish,    */
/* distribute, sublicense, and/or sell copies of the Software, and to     */
/* permit persons to whom the Software is furnished to do so, subject to  */
/* the following conditions:                                              */
/*                                                                        */
/* The above copyright notice and this permission notice shall be         */
/* included in all copies or substantial portions of the Software.        */
/*                                                                        */
/* THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,        */
/* EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF     */
/* MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. */
/* IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY   */
/* CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,   */
/* TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE      */
/* SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.                 */
/**************************************************************************/

#include "tests/test_macros.h"

TEST_FORCE_LINK(test_slider)

#include "core/input/input.h"
#include "scene/gui/scroll_container.h"
#include "scene/gui/slider.h"
#include "scene/main/scene_tree.h"
#include "scene/main/window.h"
#include "tests/display_server_mock.h"
#include "tests/signal_watcher.h"

namespace TestSlider {

static void touch(const Point2 &p_position, bool p_pressed) {
	Ref<InputEventScreenTouch> event;
	event.instantiate();
	event->set_position(p_position);
	event->set_pressed(p_pressed);
	_SEND_DISPLAYSERVER_EVENT(event);
	MessageQueue::get_singleton()->flush();
}

static void drag(const Point2 &p_from, const Point2 &p_to) {
	Ref<InputEventScreenDrag> event;
	event.instantiate();
	event->set_position(p_to);
	event->set_relative(p_to - p_from);
	_SEND_DISPLAYSERVER_EVENT(event);
	MessageQueue::get_singleton()->flush();
}

TEST_CASE("[SceneTree][Slider] Touch in a ScrollContainer") {
	const bool emulated_mouse = Input::get_singleton()->is_emulating_mouse_from_touch();
	Input::get_singleton()->set_emulate_mouse_from_touch(true);

	ScrollContainer *scroll = memnew(ScrollContainer);
	scroll->set_size(Size2(200, 200));
	scroll->set_deadzone(24);
	HSlider *slider = memnew(HSlider);
	slider->set_custom_minimum_size(Size2(180, 1000));
	slider->set_mouse_filter(Control::MOUSE_FILTER_PASS);
	slider->set_value(10);
	scroll->add_child(slider);
	SceneTree::get_singleton()->get_root()->add_child(scroll);
	SceneTree::get_singleton()->process(0);

	SIGNAL_WATCH(slider, SceneStringName(value_changed));

	SUBCASE("A swipe across the slider scrolls and never changes its value") {
		touch(Point2(90, 150), true);
		drag(Point2(90, 150), Point2(92, 120));
		drag(Point2(92, 120), Point2(94, 60));
		touch(Point2(94, 60), false);
		CHECK(scroll->get_v_scroll() > 0);
		SIGNAL_CHECK_FALSE(SceneStringName(value_changed));
	}

	SUBCASE("A drag along the slider never scrolls, even when it drifts") {
		touch(Point2(90, 150), true);
		drag(Point2(90, 150), Point2(150, 145));
		const double value = slider->get_value();
		CHECK(value > 50);
		drag(Point2(150, 145), Point2(100, 90));
		touch(Point2(100, 90), false);
		CHECK(scroll->get_v_scroll() == 0);
		CHECK(slider->get_value() < value);
		CHECK(slider->get_value() > 10);
	}

	SUBCASE("A tap sets the value on release") {
		touch(Point2(90, 150), true);
		SIGNAL_CHECK_FALSE(SceneStringName(value_changed));
		touch(Point2(90, 150), false);
		CHECK(slider->get_value() > 10);
	}

	SUBCASE("A slide works without an emulated mouse") {
		Input::get_singleton()->set_emulate_mouse_from_touch(false);
		touch(Point2(90, 150), true);
		drag(Point2(90, 150), Point2(150, 150));
		touch(Point2(150, 150), false);
		CHECK(slider->get_value() > 50);
	}

	SIGNAL_UNWATCH(slider, SceneStringName(value_changed));
	memdelete(scroll);
	Input::get_singleton()->set_emulate_mouse_from_touch(emulated_mouse);
}

} // namespace TestSlider
